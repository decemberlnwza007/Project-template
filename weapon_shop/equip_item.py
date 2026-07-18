# =====================================================
#  weapon_shop/equip_item.py — คนรับผิดชอบ: ______________________
#  หน้าที่: ซื้อและสวมใส่อาวุธให้ลูกน้อง (เช็คเงื่อนไข 2 อย่างก่อน)
# =====================================================
from data import family_members,weapons_catalog
def equip_item(person, weapon):
#   - เช็คเงิน: เงินของ person ไม่พอราคา weapon -> ซื้อไม่ได้
#   - เช็คอาวุธ: person มีอาวุธอยู่แล้ว (equipment ไม่ใช่ "ไม่มี") -> ใส่เพิ่มไม่ได้
#   - ผ่านทั้งคู่ -> หักเงิน, เปลี่ยน equipment เป็นชื่ออาวุธ, บวก bonus เข้า power
#   - return {"status": True/False, "message": ข้อความบอกผล}
    if person['money'] < weapon['price']:
        return 'เงินไม่เพียงพอสำหรับอาวุธ'
    elif person['equipment'] != 'ไม่มี' :
        return 'ใส่เพิ่มไม่ได้'
    elif person['money'] >= weapon['price'] and person['equipment'] == 'ไม่มี' :
        midas = person['money'] - weapon['price']
        person['price'] = midas
        person['equipment'] = gun['name']

        return True


        
        pass

# family_members = [
#     {"name": "Tony", "age": 35, "role": "Hitman", "power": 7, "money": 5000000, "equipment": "ไม่มี"},
#     {"name": "Luigi", "age": 28, "role": "Hitman", "power": 4, "money": 150000, "equipment": "ไม่มี"}
# ]

# weapons_catalog = {
#     "1": {"name": "สนับมือ", "price": 10000, "bonus": 2},
#     "2": {"name": "ปืนพก 9mm", "price": 50000, "bonus": 5},
#     "3": {"name": "ปืนกล Thompson", "price": 150000, "bonus": 10}
# }
# ทดสอบเฉพาะไฟล์ตัวเอง: พิมพ์  python -m weapon_shop.equip_item
if __name__ == "__main__":
    vito = {"name": "Vito", "money": 60000, "power": 5, "equipment": "ไม่มี"}
    gun = {"name": "ปืนพก 9mm", "price": 50000, "bonus": 5}

    print(equip_item(vito, gun))   # ต้องได้ status True
    print(vito)                    # เงินเหลือ 10000, power เป็น 10, equipment เป็นปืน
    print(equip_item(vito, gun))   # ครั้งที่สองต้องได้ "มีอาวุธอยู่แล้ว"
