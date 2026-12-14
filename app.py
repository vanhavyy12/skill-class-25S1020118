HOC_PHI = 90000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def dang_ky(ma_lop, ma_sv):
    lop_tim_thay = None
    for l in lop:
        if l["ma"] == ma_lop:
            lop_tim_thay = l
            break
    if lop_tim_thay is None:
        return False

    if len(lop_tim_thay["ds_sv"]) >= lop_tim_thay["si_so"]:
        return False

    if ma_sv in lop_tim_thay["ds_sv"]:
        return False

    lop_tim_thay["ds_sv"].append(ma_sv)
    return True


def xem_lop():
    tong_hoc_phi = 0
    for l in lop:
        so_sv = len(l["ds_sv"])
        print(f"{l['ma']} - {l['ten']}: {so_sv}/{l['si_so']} sinh viên")
        tong_hoc_phi += so_sv * HOC_PHI
    return tong_hoc_phi

def chuyen_lop(ma_sv, lop_cu, lop_moi):
    obj_lop_cu = None
    obj_lop_moi = None
    for l in lop:
        if l["ma"] == lop_cu:
            obj_lop_cu = l
        if l["ma"] == lop_moi:
            obj_lop_moi = l

    if obj_lop_cu is None or obj_lop_moi is None:
        return False

    if ma_sv not in obj_lop_cu["ds_sv"]:
        return False

    if len(obj_lop_moi["ds_sv"]) >= obj_lop_moi["si_so"]:
        return False

    if ma_sv in obj_lop_moi["ds_sv"]:
        return False

    obj_lop_cu["ds_sv"].remove(ma_sv)
    obj_lop_moi["ds_sv"].append(ma_sv)
    return True


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")