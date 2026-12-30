# exoskeleton-lab

Kiểm chứng số học chính xác (phân số `Fraction`, thư viện chuẩn thuần)
abstract arXiv:2612.46672 — *Multimodal physiological workload
measurement and cross-condition applicability during
exoskeleton-assisted robot retrieval* (Chengwen Zhang và cộng sự,
nộp 29/12/2026). Chỉ đọc abstract chính thức, không chạy hệ thống gốc.

## Abstract nói gì

44 nam khỏe mạnh thu hồi robot leo tường từ tính 8,2 kg trên vỏ tàu,
không exoskeleton (WO) và có exoskeleton chi trên + chi dưới (WE),
thiết kế crossover Latin square 2×2, NASA-TLX có trọng số làm tham
chiếu chủ quan. QC ghép cặp giữ 29 người (58 phiên, 174 trial). Mô
hình R-DKRC kết hợp EEG trán α/β 10 giây trước hành động + nhịp tim
ECG với mean/SD nhịp thở toàn phiên. Leave-one-subject-out, huấn
luyện chỉ trên WO, tham số đóng băng, chia median: đúng 27/29 mỗi
điều kiện (93,10%), 26/29 cả hai (89,66%), balanced accuracy 93,33%
(WO) và 90,00% (WE; CI 95% chênh lệch −16,07 tới +7,95 điểm), AUC
0,9667 và 0,9079, bắt cả 19 ca tải cao ở WE. So với chỉ hô hấp,
R-DKRC bỏ sót ít hơn 2 ca tải cao, thừa 1 false positive (+0,26 điểm
BA, McNemar p = 1,00), và cho phân loại nhị phân giống hệt fusion
trọng số cố định. Chênh lệch ghép cặp không ý nghĩa sau hiệu chỉnh
Holm. Kính Rokid RV101 hiển thị sinh lý không dây được demo.

## Phát hiện kiểm chứng

- **QC loại hơn một phần ba mẫu**: 44 → 29 người (giữ 65,91%, loại
  15 người = 34,09%), lý do loại không in trong abstract. Nếu tính
  cả người bị loại, độ đúng một điều kiện có thể từ 27/44 = 61,36%
  tới 42/44 = 95,45% — kết quả headline có điều kiện trên QC.
- **Cấu trúc lỗi suy ra được**: 2 lỗi mỗi điều kiện nhưng chỉ 3 người
  có ít nhất một lỗi (29 − 26), nên đúng 1 người sai cả hai điều
  kiện và 2 người sai một điều kiện. Wilson 95% cho 27/29 là
  78,0–98,1%: mẫu 29 người không ghim được độ đúng sát 93%.
- **CI chênh lệch quá rộng để kết luận "dùng lại không cần hiệu
  chỉnh"**: BA chênh −3,33 điểm nhưng CI 95% từ −16,07 tới +7,95
  điểm (rộng 24,02 điểm) chứa cả 0 lẫn suy giảm 16 điểm. Không ý
  nghĩa thống kê ≠ tương đương; abstract không nêu biên
  non-inferiority. AUC giảm 0,9667 → 0,9079, khung 1−AUC gấp 2,77 lần.
- **Ma trận nhầm lẫn WE khôi phục trọn**: bắt 19/19 ca high và đúng
  27/29 suy ra TN = 8, FP = 2 trên 10 ca low, specificity 80%, BA =
  (100 + 80)/2 = 90,00% khớp. Nhưng tỉ lệ high ở WE là 19/29 =
  65,52% dù nhãn chia median — ngưỡng median không chia đôi điều
  kiện WE, và nhãn là tương đối chứ không phải ngưỡng tải tuyệt đối.
  Cận dưới 95% một phía cho độ nhạy 19/19 chỉ là 85,4%.
- **WO mơ hồ hai ma trận đối xứng**: đúng 27/29 + BA 93,33% khớp cả
  (high 14, FN 0, FP 2) lẫn (high 15, FN 2, FP 0) — abstract không
  cho biết mô hình bỏ sót ca tải cao hay báo động giả ở điều kiện
  huấn luyện.
- **Phần phức tạp không đổi nhãn nào**: so với chỉ hô hấp (FN 2,
  FP 1, đúng 26/29, BA 89,74%), R-DKRC hơn ròng đúng 1 người
  (+0,26 điểm, McNemar p = 1,00); so với fusion trọng số cố định,
  phân loại nhị phân giống hệt. EEG/ECG + dual-kernel chưa chứng minh
  giá trị cộng thêm trong abstract.
- **Rò rỉ thời gian tiềm ẩn và phạm vi hẹp**: EEG lấy 10 giây trước
  hành động để tránh artefact, nhưng hô hấp dùng mean/SD toàn phiên
  — gồm thông tin sau thời điểm dự đoán, nên chưa phải dự đoán
  realtime trước hành động. Mẫu toàn nam khỏe mạnh, một robot 8,2 kg,
  tuổi không in; kính RV101 chỉ demo, không độ trễ/độ đúng hiển thị;
  effect size chênh lệch ghép cặp không in.

## Chạy

```bash
python3 benchmark.py
python3 -m unittest test_exoskeleton_lab.py -v
```

## English summary

Exact-arithmetic audit of the arXiv:2612.46672 abstract. Paired QC
drops 15 of 44 men (34.09%) with no reasons given; 27/29 correct per
condition implies one participant wrong in both and two wrong in one;
the BA difference CI (−16.07 to +7.95 points) is far too wide to
establish recalibration-free equivalence; the WE confusion matrix is
fully recoverable (TP 19, FN 0, TN 8, FP 2) while WO admits two
mirror matrices; R-DKRC beats respiration alone by a net one
participant (+0.26 BA points, McNemar p = 1.00) and matches
fixed-weight fusion exactly. Standard library only.
