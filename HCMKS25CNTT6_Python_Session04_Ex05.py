customer = 1
total_revenue = 0
count = 0
large_revenue = 0
while True:   
    invoice = int(input(f"Khách hàng {customer} - Nhập giá trị hóa đơn: "))
    access = input("Có muốn nhập tiếp không? (C/K): ")

    total_revenue += invoice
    count += 1
    if(invoice > 1000000):
        large_revenue += 1

    if(access == "K" or access == "k"):
        break   
    elif(access == "C" or access == "c"):
        customer += 1
        continue
    else:
        print("Yêu cầu không hợp lệ!")

ratio = (large_revenue * 100.0) / count

print("\n--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print(f"Tổng số hóa đơn đã xử lý: {count} hóa đơn.")
print(f"Tổng doanh thu ngày hôm nay: {total_revenue} VND.")
print(f"Số hóa đơn lớn (>= 1,000,000 VND): {large_revenue} hóa đơn.")
print(f"Tỷ lệ hóa đơn lớn đạt: {ratio:.1f}% trên tổng số đơn hàng.")