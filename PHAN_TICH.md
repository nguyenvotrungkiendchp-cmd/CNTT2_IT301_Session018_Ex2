# phan tich bai toan pharmacity

## 1 input va output

- xem lo theo han dung: khong can nhap du lieu va in danh sach lo theo han dung tu som den muon
- nhap lo moi: nhap ma lo ten thuoc va han dung neu hop le thi them vao kho
- xuat lo: lay lo co han dung som nhat ra kho
- xem lo het han: nhap ngay kiem tra va in cac lo co han dung truoc ngay do
- thoat: dung chuong trinh va thong bao so lo con lai

## 2 xu ly du lieu sai

- ngay phai dung dang yyyy-mm-dd
- nam tu 2020 den 2040
- thang tu 01 den 12
- ngay tu 01 den 31
- ma lo duoc chuyen thanh chu hoa va bo khoang trang hai dau
- ma lo rong thi bao loi
- ma lo trung thi bao loi va khong them vao kho
- ten thuoc rong thi bao loi
- kho rong khi xuat thi bao kho trong
- lo co han dung dung ngay kiem tra chua tinh la het han

## 3 vi sao chon yyyy-mm-dd

- nam dung truoc roi den thang roi den ngay
- cac phan co do dai co dinh nen so sanh chuoi cung ra dung thu tu ngay
- vi du 2026-12-01 nho hon 2027-03-15
- dang dd/mm/yyyy khong dung vi so sanh tu trai sang phai se uu tien ngay truoc roi moi den thang va nam
- vi du 01/12/2026 bi xem la nho hon 15/03/2026 vi 01 nho hon 15 trong khi ngay thuc te nam 2026 thang 12 lai sau thang 3

## 4 insertion sort

- tao ban sao cua danh sach
- bat dau tu phan tu thu hai
- lay phan tu hien tai lam phan tu can chen
- so sanh voi cac phan tu ben trai
- neu phan tu ben trai lon hon thi dich sang phai
- tiep tuc den khi tim duoc vi tri dung
- chen phan tu vao vi tri vua tim duoc
- neu cung han dung thi so sanh ma lo

## 5 luu do

\`\`\`text
bat dau
   |
   v
sao chep danh sach
   |
   v
chon phan tu thu hai
   |
   v
con phan tu de xet khong
   |
   v
so sanh voi phan tu ben trai
   |
   v
ben trai lon hon khong
   |
   +---- co ----> dich sang phai
   |                  |
   |                  v
   |             so sanh tiep
   |
   +---- khong --> chen vao vi tri
                       |
                       v
                    ket thuc
\`\`\`

## 6 so phep so sanh

- danh sach da xep: n - 1 lan so sanh
- danh sach gan xep xong: voi 3001 lo trong bai kiem tra co 2999 lan so sanh cho 3000 lo dau va 3000 lan so sanh de chen lo cuoi tong cong la 5999 lan
- danh sach xep nguoc: n * (n - 1) / 2 lan so sanh

insertion sort rat nhanh khi danh sach da gan nhu xep xong
