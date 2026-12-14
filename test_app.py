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

    def test_xem_lop_chua_co_sv(self):
        self.assertEqual(app.xem_lop(), 0)

    def test_xem_lop_tinh_tong_hoc_phi(self):
        app.dang_ky("L01", "SV01")
        app.dang_ky("L01", "SV02")
        app.dang_ky("L02", "SV03")
        self.assertEqual(app.xem_lop(), 270000)

    def test_chuyen_lop_thanh_cong(self):
        app.dang_ky("L01", "SV01")
        self.assertTrue(app.chuyen_lop("SV01", "L01", "L02"))
        self.assertNotIn("SV01", app.lop[0]["ds_sv"])
        self.assertIn("SV01", app.lop[1]["ds_sv"])

    def test_chuyen_lop_that_bai_giu_nguyen_du_lieu(self):
        app.dang_ky("L01", "SV01")
        # Lớp không tồn tại
        self.assertFalse(app.chuyen_lop("SV01", "L01", "L99"))
        # SV không có trong lớp cũ
        self.assertFalse(app.chuyen_lop("SV02", "L01", "L02"))
        # Lớp mới đã đủ sĩ số (L03 sĩ số 2)
        app.dang_ky("L03", "SV02")
        app.dang_ky("L03", "SV03")
        self.assertFalse(app.chuyen_lop("SV01", "L01", "L03"))
        # SV đã có trong lớp mới
        app.dang_ky("L02", "SV01")
        self.assertFalse(app.chuyen_lop("SV01", "L01", "L02"))
        # Đảm bảo SV01 vẫn nguyên vẹn trong L01
        self.assertIn("SV01", app.lop[0]["ds_sv"])

    
if __name__ == "__main__":
    unittest.main()