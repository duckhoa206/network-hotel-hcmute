"""Sinh lệnh VLAN và access cho khách sạn 5 tầng của nhóm 06."""

import argparse
import csv
import io
import shutil
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

HEADER = "switch,vlan_id,vlan_name,port"
DEFAULT_OUTPUT = Path(__file__).resolve().parent / "outputs"

# RULE mục 4. Thứ tự switch trong bảng cũng là thứ tự xuất file.
VLAN_NAMES = {
    10: "GUEST_F1",
    20: "GUEST_F2",
    30: "GUEST_F3",
    40: "GUEST_F4",
    50: "GUEST_F5",
    55: "RECEPTION",
    60: "RESTAURANT",
    70: "MANAGEMENT",
    80: "CAMERA",
    90: "SERVER",
}
MAIN_VLANS = set(VLAN_NAMES) - {60}
ACCESS_PORTS = {
    "N06-SW-CORE": {"Fa0/6": 90, "Fa0/7": 55, "Fa0/8": 70, "Fa0/9": 80},
    "N06-SW-F1": {"Fa0/1": 10},
    "N06-SW-F2": {"Fa0/1": 20},
    "N06-SW-F3": {"Fa0/1": 30},
    "N06-SW-F4": {"Fa0/1": 40},
    "N06-SW-F5": {"Fa0/1": 50},
    "N06-SW-REST": {"Fa0/1": 60, "Gi0/1": 60},
}
TRUNKS = {
    "N06-SW-CORE": {"Gi0/1", "Fa0/1", "Fa0/2", "Fa0/3", "Fa0/4", "Fa0/5"},
    "N06-SW-F1": {"Fa0/23", "Fa0/24"},
    "N06-SW-F2": {"Fa0/23", "Fa0/24"},
    "N06-SW-F3": {"Fa0/24"},
    "N06-SW-F4": {"Fa0/24"},
    "N06-SW-F5": {"Fa0/24"},
    "N06-SW-REST": set(),
}


def read_csv(path):
    raw = path.read_bytes()
    if not raw:
        raise ValueError("File CSV rỗng.")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as error:
        prefix = raw[:error.start].replace(b"\r\n", b"\n")
        line = 1 + prefix.count(b"\n") + prefix.count(b"\r")
        raise ValueError(f"Dòng {line}: dữ liệu UTF-8 không hợp lệ.") from error

    stream = io.StringIO(text, newline="")
    if stream.readline().rstrip("\r\n") != HEADER:
        raise ValueError(f"Dòng 1: header phải là {HEADER}")

    rows = []
    reader = csv.reader(stream, strict=True)
    # Đã đọc header riêng nên bản ghi đầu tiên bắt đầu ở dòng 2.
    line = 2
    try:
        for fields in reader:
            if len(fields) != 4:
                raise ValueError(f"Dòng {line}: cần 4 trường, nhận được {len(fields)}.")
            rows.append((line, *fields))
            line = reader.line_num + 2
    except csv.Error as error:
        raise ValueError(f"Dòng {line}: sai cú pháp CSV ({error}).") from error
    if not rows:
        raise ValueError("CSV chỉ có header, thiếu dữ liệu.")
    return rows


def required_vlans(switch):
    return {60} if switch == "N06-SW-REST" else MAIN_VLANS


def validate_and_group(rows):
    # Mỗi switch có hai bảng riêng để cùng tên cổng ở hai tầng vẫn hợp lệ.
    groups = {switch: {"vlans": {}, "ports": {}} for switch in ACCESS_PORTS}
    declarations_without_port = set()
    for line, switch, raw_id, name, port in rows:
        if switch not in groups:
            raise ValueError(f"Dòng {line}: switch {switch!r} ngoài danh sách.")
        if not raw_id.isascii() or not raw_id.isdecimal():
            raise ValueError(f"Dòng {line}: VLAN ID {raw_id!r} phải là số nguyên.")
        digits = raw_id.lstrip("0")
        if not digits or len(digits) > 4 or int(digits) > 4094:
            raise ValueError(f"Dòng {line}: VLAN ID {raw_id!r} ngoài khoảng 1–4094.")
        vlan = int(digits)
        if vlan not in required_vlans(switch):
            raise ValueError(f"Dòng {line}: {switch} không cho phép VLAN {vlan}.")
        if name != VLAN_NAMES[vlan]:
            raise ValueError(
                f"Dòng {line}: VLAN {vlan} phải có tên {VLAN_NAMES[vlan]}, nhận {name!r}."
            )

        # Hai cổng REST dùng chung một khai báo VLAN 60.
        groups[switch]["vlans"][vlan] = name
        if not port:
            key = (switch, vlan)
            if key in declarations_without_port:
                raise ValueError(f"Dòng {line}: {switch} trùng khai báo VLAN {vlan} không có cổng.")
            declarations_without_port.add(key)
            continue

        ports = groups[switch]["ports"]
        location = f"Dòng {line}: {switch} {port}"
        if port in ports:
            raise ValueError(f"{location} bị trùng cổng access.")
        if port in TRUNKS[switch]:
            raise ValueError(f"{location} là cổng trunk.")
        if port not in ACCESS_PORTS[switch]:
            raise ValueError(f"{location} ngoài danh sách cổng access.")
        expected = ACCESS_PORTS[switch][port]
        if vlan != expected:
            raise ValueError(f"{location} phải thuộc VLAN {expected}, nhận VLAN {vlan}.")
        ports[port] = vlan

    check_completeness(groups)
    return groups


def check_completeness(groups):
    # Dữ liệu thiếu chỉ xác định được sau khi đọc hết file.
    missing = []
    for switch, group in groups.items():
        if not group["vlans"]:
            missing.append(f"Thiếu switch {switch}.")
            continue
        for vlan in sorted(required_vlans(switch) - group["vlans"].keys()):
            missing.append(f"{switch} thiếu VLAN {vlan}.")
        for port, vlan in ACCESS_PORTS[switch].items():
            if port not in group["ports"]:
                missing.append(f"{switch} thiếu cổng {port} cho VLAN {vlan}.")
    if missing:
        raise ValueError("\n".join(missing))


def generate_config(group):
    lines = ["enable", "configure terminal"]
    for vlan, name in sorted(group["vlans"].items()):
        lines.extend([f"vlan {vlan}", f" name {name}", "exit"])
    for port, vlan in sorted(group["ports"].items()):
        lines.extend([
            f"interface {port}",
            " switchport mode access",
            f" switchport access vlan {vlan}",
            "exit",
        ])
    lines.append("end")
    return "\n".join(lines) + "\n"


def write_outputs(output_dir, configs):
    output_dir.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output_dir) as temp:
        staging = Path(temp)
        # Ghi đủ bộ mới và sao lưu từng file cũ trước khi thay thế.
        for filename, content in configs.items():
            target = output_dir / filename
            (staging / filename).write_text(content, encoding="utf-8", newline="\n")
            if target.is_symlink() or (target.exists() and not target.is_file()):
                raise OSError(f"Đích ghi không phải file thông thường: {target}")
            if target.exists():
                shutil.copyfile(target, staging / (filename + ".bak"))

        replaced = []
        try:
            for filename in configs:
                (staging / filename).replace(output_dir / filename)
                replaced.append(filename)
        except OSError:
            # Hoàn tác các file đã thay trong lần chạy này.
            for filename in reversed(replaced):
                backup = staging / (filename + ".bak")
                target = output_dir / filename
                if backup.exists():
                    backup.replace(target)
                else:
                    target.unlink()
            raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path, help="File CSV của nhóm 06")
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT,
                        help="Thư mục nhận cấu hình (mặc định: outputs cạnh main.py)")
    args = parser.parse_args()
    try:
        rows = read_csv(args.csv_file)
        groups = validate_and_group(rows)
        configs = {
            f"{switch}.txt": generate_config(group)
            for switch, group in groups.items()
        }
        write_outputs(args.output_dir, configs)
    except (ValueError, OSError) as error:
        print(f"Lỗi: {error}", file=sys.stderr)
        return 1

    vlan_count = sum(len(group["vlans"]) for group in groups.values())
    access_count = sum(len(group["ports"]) for group in groups.values())
    print(f"{len(rows)} dòng dữ liệu, {len(groups)} switch, "
          f"{vlan_count} khối VLAN, {access_count} khối access.")
    for filename in configs:
        print(args.output_dir / filename)
    return 0


if __name__ == "__main__":
    # Console Windows chuyển hướng qua pipe có thể dùng bảng mã cp1258.
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
