def validasi_input(nilai, nama_field="nilai"):
    try:
        if nilai < 0:
            return False, f"{nama_field} tidak boleh negatif!"
        return True,nilai
    except:
        return False, f"{nama_field} harus berupa angka!"

def pembulatan_nominal(nominal):
    import math
    return math.ceil(nominal/100) * 100