"""In 6 bảng kiểm chứng abstract arXiv:2612.46672."""
import exoskeleton_lab as lab


def pct(fr):
    return f"{float(fr) * 100:.2f}%"


print("== 1. Mẫu và QC ==")
print(f"{lab.RECRUITED} nam khỏe mạnh -> giữ {lab.RETAINED} "
      f"({pct(lab.retention_rate())}), loại {lab.dropped()} "
      f"({pct(1 - lab.retention_rate())}) sau QC ghép cặp, lý do không in")
print(f"{lab.SESSIONS} phiên, {lab.TRIALS} trial = "
      f"{float(lab.trials_per_session()):.0f} trial/phiên; robot "
      f"{float(lab.ROBOT_KG)} kg, toàn nam, tuổi không in")

print("\n== 2. Độ đúng từng điều kiện và cả hai ==")
print(f"mỗi điều kiện {lab.CORRECT_PER_CONDITION}/{lab.RETAINED} "
      f"= {pct(lab.accuracy_per_condition())}; cả hai "
      f"{lab.CORRECT_BOTH}/{lab.RETAINED} = {pct(lab.accuracy_both())}")
wb, wo = lab.error_structure()
print(f"suy ra {wb} người sai cả hai điều kiện, {wo} người sai một điều kiện")
lo, hi = lab.wilson_interval(27, 29)
print(f"Wilson 95% cho 27/29: {lo * 100:.1f}-{hi * 100:.1f}%")

print("\n== 3. Balanced accuracy và CI chênh lệch ==")
print(f"BA WO {pct(lab.BA_WO)} -> WE {pct(lab.BA_WE)}, chênh "
      f"{float(lab.ba_difference_points()):.2f} điểm")
print(f"CI 95% chênh lệch {float(lab.CI_LOW):.2f} tới "
      f"+{float(lab.CI_HIGH):.2f} điểm, rộng "
      f"{float(lab.ci_width_points()):.2f} điểm: chứa 0 và cả suy giảm "
      "16 điểm, không chứng minh tương đương/non-inferiority")
print(f"AUC {float(lab.AUC_WO):.4f} -> {float(lab.AUC_WE):.4f}; "
      f"khung 1-AUC gấp {float(lab.auc_error_ratio()):.4f}x")

print("\n== 4. Ma trận nhầm lẫn WE suy ra ==")
c = lab.we_confusion()
print(f"high {lab.HIGH_WE}/{lab.RETAINED} ({pct(lab.high_prevalence_we())}) "
      f"dù chia median; TP={c['tp']} FN={c['fn']} TN={c['tn']} FP={c['fp']}, "
      f"specificity {pct(lab.we_specificity())}, BA = (100+80)/2 = 90,00%")
print(f"bắt 19/19: cận dưới 95% một phía của độ nhạy "
      f"{lab.sensitivity_lower_bound_19_of_19() * 100:.1f}%")
print(f"WO: các ma trận khớp 27/29 + BA 93,33% là "
      f"{lab.wo_confusion_possibilities()} (high, low, fn, fp) — "
      "abstract không phân biệt được hai khả năng đối xứng")

print("\n== 5. So với chỉ hô hấp và fusion trọng số cố định ==")
r = lab.respiration_confusion()
print(f"chỉ hô hấp: FN={r['fn']} FP={r['fp']} đúng {r['correct']}/29, "
      f"BA {pct(r['ba'])}; R-DKRC hơn 0,26 điểm = ròng 1 người, "
      "McNemar p=1,00")
print("phân loại nhị phân R-DKRC giống hệt fixed-weight fusion: "
      "độ phức tạp dual-kernel không đổi một nhãn nào trong abstract")

print("\n== 6. Giới hạn đọc được ==")
lo_b, hi_b = lab.accuracy_bounds_if_dropped_counted()
print(f"nếu tính cả 15 người bị loại: độ đúng một điều kiện nằm trong "
      f"{pct(lo_b)}-{pct(hi_b)} tùy họ đúng/sai")
print("EEG 10 giây trước hành động nhưng hô hấp mean/SD toàn phiên "
      "(dùng thông tin sau thời điểm dự đoán); median split là nhãn "
      "tương đối, không phải ngưỡng tải tuyệt đối; chênh lệch ghép cặp "
      "không ý nghĩa sau Holm nhưng không in effect size; kính Rokid "
      "RV101 chỉ demo, không độ trễ/độ đúng hiển thị")
