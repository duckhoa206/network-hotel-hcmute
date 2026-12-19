"""Kiểm thử CLI và đầu ra CLO4 theo RULE Đề 06, mục 4 và 8."""

import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import main

ROOT = Path(__file__).resolve().parents[1]
VALID = ROOT / "hotel_vlans.csv"
DATA = ROOT / "tests" / "data"

# Bảng đối chiếu độc lập theo mục 4. Dùng thứ tự lệnh yêu cầu trong mục 8.
MAIN_VLANS = [
    (10, "GUEST_F1"), (20, "GUEST_F2"), (30, "GUEST_F3"),
    (40, "GUEST_F4"), (50, "GUEST_F5"), (55, "RECEPTION"),
    (70, "MANAGEMENT"), (80, "CAMERA"), (90, "SERVER"),
]
FLOORS = {"F1": 10, "F2": 20, "F3": 30, "F4": 40, "F5": 50}
ACCESS = {
    "CORE": [("Fa0/6", 90), ("Fa0/7", 55), ("Fa0/8", 70), ("Fa0/9", 80)],
    "REST": [("Fa0/1", 60), ("Gi0/1", 60)],
}
for floor, vlan in FLOORS.items():
    ACCESS[floor] = [("Fa0/1", vlan)]


class TestCLO4(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.output = self.folder / "out"
        self.lines = VALID.read_text(encoding="utf-8").splitlines()

    def save_csv(self, lines):
        path = self.folder / "input.csv"
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return path

    def run_cli(self, path):
        return subprocess.run(
            [sys.executable, ROOT / "main.py", path, "--output-dir", self.output],
            cwd=self.folder, capture_output=True, encoding="utf-8", timeout=15,
        )

    def check_error(self, path, *messages):
        result = self.run_cli(path)
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertEqual(result.stdout, "")
        self.assertNotIn("Traceback", result.stderr)
        self.assertTrue(result.stderr.startswith("Lỗi:"), result.stderr)
        for message in messages:
            self.assertIn(message, result.stderr)
        return result.stderr

    def run_valid(self):
        result = self.run_cli(VALID)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        self.assertEqual(
            {p.name for p in self.output.iterdir()},
            {f"N06-SW-{switch}.txt" for switch in ACCESS},
        )
        return result.stdout

    def config(self, switch):
        return (self.output / f"N06-SW-{switch}.txt").read_text(encoding="utf-8").splitlines()

    def change_line(self, number, value):
        lines = self.lines.copy()
        lines[number - 1] = value
        return self.save_csv(lines)

    def snapshot(self):
        return {
            path.name: (path.read_bytes(), path.stat().st_mtime_ns)
            for path in self.output.iterdir()
        }

    def test_A01_all_ios_commands(self):
        summary = self.run_valid()
        self.assertIn("56 dòng dữ liệu, 7 switch, 55 khối VLAN, 11 khối access.", summary)
        vlan_count = access_count = 0
        for switch, ports in ACCESS.items():
            with self.subTest(switch=switch):
                vlans = [(60, "RESTAURANT")] if switch == "REST" else MAIN_VLANS
                expected = ["enable", "configure terminal"]
                for vlan, name in vlans:
                    expected.extend([f"vlan {vlan}", f" name {name}", "exit"])
                for port, vlan in ports:
                    expected.extend([
                        f"interface {port}",
                        " switchport mode access",
                        f" switchport access vlan {vlan}",
                        "exit",
                    ])
                actual = self.config(switch)
                self.assertEqual(actual, expected + ["end"])
                vlan_count += sum(line.startswith("vlan ") for line in actual)
                access_count += actual.count(" switchport mode access")
        self.assertEqual((vlan_count, access_count), (55, 11))

    def test_A02_rest_two_ports_one_vlan(self):
        self.run_valid()
        lines = self.config("REST")
        self.assertEqual([s for s in lines if s.startswith("vlan ")], ["vlan 60"])
        for port in ("Fa0/1", "Gi0/1"):
            index = lines.index(f"interface {port}")
            self.assertEqual(lines[index + 2], " switchport access vlan 60")

    def test_A03_same_port_on_five_floors(self):
        self.run_valid()
        for floor, vlan in FLOORS.items():
            with self.subTest(floor=floor):
                lines = self.config(floor)
                index = lines.index("interface Fa0/1")
                self.assertEqual(lines[index + 2], f" switchport access vlan {vlan}")

    def test_A04_repeat_identical_bytes(self):
        self.run_valid()
        before = {p.name: p.read_bytes() for p in self.output.iterdir()}
        self.run_valid()
        self.assertEqual(before, {p.name: p.read_bytes() for p in self.output.iterdir()})

    def test_B01_vlan_out_of_range(self):
        self.check_error(DATA / "invalid_vlan.csv", "Dòng 2:", "4095", "ngoài khoảng 1–4094")

    def test_B02_non_integer_vlan(self):
        path = self.change_line(2, "N06-SW-CORE,10.5,GUEST_F1,")
        self.check_error(path, "Dòng 2:", "10.5", "phải là số nguyên")

    def test_B03_duplicate_access_port(self):
        self.check_error(DATA / "duplicate_port.csv", "Dòng 58:", "N06-SW-CORE Fa0/7",
                         "trùng cổng access")

    def test_B04_core_uplink_is_trunk(self):
        self.check_error(DATA / "trunk_port.csv", "Dòng 2:", "N06-SW-CORE Gi0/1", "cổng trunk")

    def test_B09_same_port_two_different_vlans(self):
        self.check_error(DATA / "conflicting_port.csv", "Dòng 3:",
                         "N06-SW-CORE Fa0/7", "trùng cổng access")
        self.assertFalse(self.output.exists())

    def test_B05_conflicting_vlan_name(self):
        self.check_error(DATA / "conflicting_name.csv", "Dòng 11:",
                         "VLAN 10 phải có tên GUEST_F1", "GUEST_F2")

    def test_B06_access_on_wrong_vlan(self):
        path = self.change_line(11, "N06-SW-F1,20,GUEST_F2,Fa0/1")
        self.check_error(path, "Dòng 11:", "N06-SW-F1 Fa0/1", "phải thuộc VLAN 10", "nhận VLAN 20")

    def test_B07_unknown_switch(self):
        path = self.change_line(2, "N06-SW-F6,10,GUEST_F1,")
        self.check_error(path, "Dòng 2:", "N06-SW-F6", "ngoài danh sách")

    def test_B08_duplicate_vlan_without_port(self):
        # F01: lặp nguyên dòng 2, giữ dữ liệu hợp lệ ban đầu.
        path = self.save_csv(self.lines + ["N06-SW-CORE,10,GUEST_F1,"])
        self.check_error(path, "Dòng 58:", "N06-SW-CORE", "trùng khai báo VLAN 10")
        self.assertFalse(self.output.exists())

    def test_C01_missing_header_column(self):
        self.check_error(DATA / "missing_column.csv", "Dòng 1:",
                         "header phải là switch,vlan_id,vlan_name,port")

    def test_C02_wrong_field_count(self):
        for count, row in [(3, "N06-SW-CORE,10,GUEST_F1"), (5, "N06-SW-CORE,10,GUEST_F1,,")]:
            with self.subTest(count=count):
                self.check_error(self.change_line(2, row), "Dòng 2:", f"cần 4 trường, nhận được {count}")

    def test_C03_missing_switch(self):
        path = self.save_csv([row for row in self.lines if not row.startswith("N06-SW-F3,")])
        error = self.check_error(path, "Thiếu switch N06-SW-F3")
        self.assertNotIn("Dòng", error)

    def test_C04_missing_vlan(self):
        path = self.save_csv(self.lines[:1] + self.lines[2:])
        error = self.check_error(path, "N06-SW-CORE thiếu VLAN 10")
        self.assertNotIn("Dòng", error)

    def test_C05_missing_access_port(self):
        path = self.save_csv(self.lines[:-1])
        error = self.check_error(path, "N06-SW-REST thiếu cổng Gi0/1 cho VLAN 60")
        self.assertNotIn("Dòng", error)

    def test_C06_empty_or_header_only(self):
        path = self.folder / "empty.csv"
        for text, reason in [("", "File CSV rỗng"), (self.lines[0] + "\n", "chỉ có header")]:
            with self.subTest(reason=reason):
                path.write_text(text, encoding="utf-8")
                self.check_error(path, reason)

    def test_C07_bad_csv_or_utf8(self):
        with self.subTest(kind="csv"):
            path = self.change_line(2, 'N06-SW-CORE,10,"GUEST_F1,')
            self.check_error(path, "Dòng 2:", "sai cú pháp CSV")
        with self.subTest(kind="utf8"):
            path = self.folder / "bad_utf8.csv"
            path.write_bytes(VALID.read_bytes().replace(b"RESTAURANT", b"\xff", 1))
            self.check_error(path, "Dòng 56:", "UTF-8 không hợp lệ")

    def test_D01_invalid_input_no_output_dir(self):
        self.check_error(DATA / "invalid_vlan.csv", "Dòng 2:", "4095", "ngoài khoảng")
        self.assertFalse(self.output.exists())

    def test_D02_invalid_input_preserves_existing_files(self):
        self.run_valid()
        before = self.snapshot()
        self.check_error(DATA / "invalid_vlan.csv", "Dòng 2:", "4095", "ngoài khoảng")
        self.assertEqual(self.snapshot(), before)
        duplicate = self.save_csv(self.lines + [self.lines[1]])
        self.check_error(duplicate, "Dòng 58:", "trùng khai báo VLAN 10")
        self.assertEqual(self.snapshot(), before)

    def test_D03_invalid_destination(self):
        # Dùng thư mục trùng tên file để tạo lỗi ghi thật, không đổi quyền.
        blocked = self.output / "N06-SW-F3.txt"
        blocked.mkdir(parents=True)
        self.check_error(VALID, "Đích ghi không phải file thông thường", blocked.name)
        self.assertTrue(blocked.is_dir())
        self.assertEqual(list(self.output.iterdir()), [blocked])

    def test_D04_rollback_after_partial_replace(self):
        self.output.mkdir()
        configs = {f"N06-SW-{s}.txt": f"new {s}\n" for s in ("CORE", "F1", "F2", "F3")}
        # CORE và F2 có bản cũ. F1 vừa tạo phải được gỡ khi hoàn tác.
        for name in ("N06-SW-CORE.txt", "N06-SW-F2.txt", "N06-SW-F3.txt", "other.txt"):
            (self.output / name).write_bytes(f"old {name}".encode())
        before = {p.name: p.read_bytes() for p in self.output.iterdir()}
        real_replace = Path.replace
        updated = []

        def fail_at_f3(source, target):
            if source.name == "N06-SW-F3.txt":
                for name in updated:
                    self.assertEqual((self.output / name).read_bytes(), configs[name].encode())
                raise OSError("D04: lỗi thay thế F3")
            result = real_replace(source, target)
            if source.suffix == ".txt":
                updated.append(source.name)
            return result

        with patch.object(Path, "replace", fail_at_f3):
            with self.assertRaisesRegex(OSError, "D04: lỗi thay thế F3"):
                main.write_outputs(self.output, configs)

        self.assertEqual(updated, ["N06-SW-CORE.txt", "N06-SW-F1.txt", "N06-SW-F2.txt"])
        self.assertEqual({p.name: p.read_bytes() for p in self.output.iterdir()}, before)
