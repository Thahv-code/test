list_xe = [
    {
    "id": "1",
    "type": "xe may",
    "owner": "Nguyen Van A"
    },
    {
    "id": "2",
    "type": "o to",
    "owner": "Tran Van B"
    }
]


print('''
    ===== QUẢN LÝ BÃI XE - SMART PARKING
      1. Thêm xe mới vào bãi
      2. Hiển thị danh sách xe
      3. Tìm kiếm xe theo mã
      4. Xóa xe khỏi bãi
      5. Thoát
''')   
while True :
    choice = input("Nhập lựa chọn từ 1 - 5: ")
    match choice:
        case "1":
            new_id = input("Nhập mã xe: ")
            new_type = input("Nhập loại xe: ")
            if new_type == "":
                print("Loại xe không được để trống")
                continue
            new_owner = input("Nhập chủ xe: ")
            if new_owner == "":
                print("Chủ xe không được để trống")
                continue
            list_xe.append({
                "id": new_id,
                "type": new_type,
                "owner": new_owner
            })
            print("Đã thêm xe mới vào bãi")
            
        case "2":
            if len(list_xe) == 0:
                print("Bãi xe hiện đang trống!")
            else:
                print(f"{'ID' :<6} | {'Loại xe' :<10} | {'Chủ xe'}")
                for xe in list_xe:
                    print(f"{xe['id']:<6} | {xe['type']:<10} | {xe['owner']}")

        case "3":
            search_id = input("Nhập mã xe cần tìm: ")
            found = False
            for xe in list_xe:
                if xe["id"] == search_id:
                    print("Xe tìm thấy:")
                    print(f"ID: {xe['id']}")
                    print(f"Loại xe: {xe['type']}")
                    print(f"Chủ xe: {xe['owner']}")
                    found = True
                    break
            if not found:
                print("Không tìm thấy xe với mã đã nhập")

        case "5":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng thử lại")
 
            
            
    
    