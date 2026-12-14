import unittest
import app


class TestSkillClass(unittest.TestCase):
    def setUp(self):
        app.lop[0]["ds_sv"] = []
        app.lop[1]["ds_sv"] = []
        app.lop[2]["ds_sv"] = []

    def test_dang_ky_hop_le(self):
        self.assertTrue(app.dang_ky("L01", "SV01"))
        self.assertTrue(app.dang_ky("L01", "SV02"))
        self.assertEqual(app.lop[0]["ds_sv"], ["SV01", "SV02"])

    def test_dang_ky_loi(self):
        self.assertFalse(app.dang_ky("L99", "SV01"))  # Lớp không tồn tại
        app.dang_ky("L01", "SV01")
        self.assertFalse(app.dang_ky("L01", "SV01"))  # Trùng sinh viên
        app.dang_ky("L01", "SV02")
        self.assertFalse(app.dang_ky("L01", "SV03"))  # Đủ sĩ số (2)


if __name__ == "__main__":
    unittest.main()