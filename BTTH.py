branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
target_achieved = [True, True, False, True, False] 

check = True

while check:
    menu = """
    ===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
    1. Hiển thị báo cáo doanh thu tổng hợp
    2. Thống kê chi nhánh Cao nhất / Thấp nhất
    3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
    4. Thoát chương trình
    ================================================
    """

    print(menu)

    choice = int(input("Nhập lựa chọn của bạn (1-4): "))
    match choice:
        case 1:
            print("--- BÁO CÁO DOANH THU TỔNG HỢP ---")
            print("\n--- BÁO CÁO DOANH THU TỔNG HỢP ---")
            print(f"{'Tên Cơ Sở':<25} | {'Doanh Thu':<12} | {'Trạng Thái'}")
            print("---------------------------------------------------------------")
            for i in range(len(branch_names)):
                name = branch_names[i]
                revenue = daily_revenues[i]
                status = target_achieved[i]
                
                if status == True:
                    status_text = "Đạt"
                else:
                    status_text = "Không đạt"

                print(f"{name:<25} | {revenue:<12} | {status_text}")
                
            print("---------------------------------------------------------------")
            total_revenue = sum(daily_revenues)
            print(f"=> TỔNG DOANH THU TOÀN VÙNG: {total_revenue} VND\n")
            

        case 2:
            max_index = 0
            min_index = 0

            max_revenue = max(daily_revenues)
            min_revenue = min(daily_revenues)

            for i in range(len(daily_revenues)):
                if daily_revenues[i] == max_revenue:
                    max_index = max_revenue
                elif daily_revenues[i] == min_revenue:
                    min_index = min_revenue

            print(f"Cơ sở có doanh thu cao nhất: {max_index}")
            print(f"Cơ sở có doanh thu thấp nhất: {min_index}")

        case 3:
            failed_braches = []
            for i in range(len(target_achieved)):
                if target_achieved[i] == False:
                    failed_braches.append(branch_names[i])

            print("--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ---")
            print(f"{failed_braches}")
            print()
        case 4:
            print("Đã thoát chương trình!")
            check = False
        case _:
            print("Không có lựa chọn hợp lệ!")

