while True:
    
    print("\n=========================================================")
    print("      RIKKEI EDUCATION: MANAGEMENT STATISTIC SYSTEM      ")
    print("=========================================================")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Hiển thị hướng dẫn sử dụng")
    print("3. Thoát chương trình")
    print("=========================================================")
    
    user_choice = input("Vui lòng chọn chức năng (1-3): ").strip()
    
    if user_choice == "3":
        print("\n[INFO] Thoát chương trình. Cảm ơn bạn đã sử dụng hệ thống!")
        break  
        
    elif user_choice == "2":
        print("\n----------------- HƯỚNG DẪN SỬ DỤNG -----------------")
        print("* Chức năng 1 giúp bạn nhập dữ liệu từ các chi nhánh và lớp học.")
        print("* Quy tắc nhập liệu:")
        print("  - Số lượng chi nhánh, số lớp, số học viên phải là số nguyên.")
        print("  - Sĩ số học viên của một lớp bắt buộc phải từ 0 trở lên.")
        print("* Quy tắc thống kê:")
        print("  - Hệ thống tự động tính tổng học viên của từng chi nhánh.")
        print("  - Tìm ra chi nhánh dẫn đầu quy mô đào tạo.")
        print("  - Cảnh báo các lớp có sĩ số cảnh báo (dưới 10 học viên).")
        print("-----------------------------------------------------")
        input("\nBấm phím Enter để quay lại Menu chính...")
        
    elif user_choice == "1":
        print("\n--- BẮT ĐẦU TIẾN TRÌNH NHẬP LIỆU THỐNG KÊ ---")
        
        total_branches = int(input("Nhập số lượng chi nhánh cần kiểm tra: "))

        max_students = -1
        best_branch_index = 0

        low_enrollment_classes = []

        for branch_index in range(1, total_branches + 1):
            print(f"\n>> CHI NHÁNH THỨ {branch_index}:")
            total_classes = int(input(f"   Nhập số lớp học của Chi nhánh {branch_index}: "))

            branch_total_students = 0

            for class_index in range(1, total_classes + 1):
                
                while True:
                    student_count = int(input(f"      Nhập số học viên của lớp thứ {class_index}: "))
                    if student_count >= 0:
                        break  
                    else:
                        print("      [LỖI] Số học viên không thể là số âm. Vui lòng nhập lại!")

                branch_total_students += student_count

                if student_count < 10:
                    warning_info = f"Chi nhánh {branch_index} - Lớp thứ {class_index} ({student_count} học viên)"
                    low_enrollment_classes.append(warning_info)

            print(f"   => Tổng số học viên của Chi nhánh {branch_index} là: {branch_total_students} học viên")

            if branch_total_students > max_students:
                max_students = branch_total_students
                best_branch_index = branch_index

        print("\n=========================================================")
        print("             BÁO CÁO TỔNG HỢP CUỐI NGÀY                  ")
        print("=========================================================")
        
        if best_branch_index > 0:
            print(f" Chi nhánh có tổng số học viên cao nhất:")
            print(f"   -> Chi nhánh {best_branch_index} ({max_students} học viên)")

        print(f"\nDanh sách các lớp có sĩ số dưới 10 học viên:")
        if len(low_enrollment_classes) == 0:
            print("   [OK] Tuyệt vời! Không có lớp nào dưới 10 học viên tại toàn bộ các chi nhánh.")
        else:
            for alert_class in low_enrollment_classes:
                print(f"   - {alert_class}")
        print("=========================================================")
        
        input("\nBáo cáo đã xuất xong. Bấm phím Enter để trở về Menu chính...")

    else:
        print("\n[CẢNH BÁO] Lựa chọn không hợp lệ! Bạn chỉ được chọn số 1, 2 hoặc 3.")
        print("Vui lòng nhìn kỹ Menu và thao tác lại.")