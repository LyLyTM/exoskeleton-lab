"""Kiểm chứng số học chính xác abstract arXiv:2612.46672.

Chỉ dùng số liệu trong abstract chính thức; kịch bản mẫu số là minh
họa. Thư viện chuẩn thuần, phân số Fraction.
"""
from fractions import Fraction
import math

RECRUITED = 44                 # healthy men
RETAINED = 29                  # after paired QC
SESSIONS = 58
TRIALS = 174
CORRECT_PER_CONDITION = 27     # 27/29 in each of WO and WE
CORRECT_BOTH = 26              # 26/29 in both conditions
BA_WO = Fraction(9333, 10000)  # balanced accuracy, no exoskeleton
BA_WE = Fraction(9000, 10000)  # balanced accuracy, with exoskeleton
CI_LOW = Fraction(-1607, 100)  # percentage points, WE - WO difference
CI_HIGH = Fraction(795, 100)
AUC_WO = Fraction(9667, 10000)
AUC_WE = Fraction(9079, 10000)
HIGH_WE = 19                   # high-workload WE cases, all detected
RESPIRATION_BA_GAIN = Fraction(26, 100)  # +0.26 points vs respiration
ROBOT_KG = Fraction(82, 10)


def retention_rate():
    return Fraction(RETAINED, RETAINED + (RECRUITED - RETAINED))


def dropped():
    return RECRUITED - RETAINED


def trials_per_session():
    return Fraction(TRIALS, SESSIONS)


def accuracy_per_condition():
    return Fraction(CORRECT_PER_CONDITION, RETAINED)


def accuracy_both():
    return Fraction(CORRECT_BOTH, RETAINED)


def error_structure():
    """2 lỗi mỗi điều kiện, 3 người có ít nhất một lỗi (29-26):
    suy ra đúng 1 người sai cả hai, 2 người sai một điều kiện."""
    errors_each = RETAINED - CORRECT_PER_CONDITION
    people_with_error = RETAINED - CORRECT_BOTH
    wrong_both = 2 * errors_each - people_with_error
    wrong_one = people_with_error - wrong_both
    return wrong_both, wrong_one


def ba_difference_points():
    return (BA_WE - BA_WO) * 100


def ci_width_points():
    return CI_HIGH - CI_LOW


def auc_error_ratio():
    """(1-AUC) ở WE gấp bao nhiêu lần WO."""
    return (1 - AUC_WE) / (1 - AUC_WO)


def we_confusion():
    """TP=19/19 high; đúng 27/29 nên TN=8, FP=2 trên 10 low."""
    tp = HIGH_WE
    tn = CORRECT_PER_CONDITION - tp
    low = RETAINED - HIGH_WE
    fp = low - tn
    return {"tp": tp, "fn": 0, "tn": tn, "fp": fp, "low": low}


def we_specificity():
    c = we_confusion()
    return Fraction(c["tn"], c["low"])


def high_prevalence_we():
    return Fraction(HIGH_WE, RETAINED)


def respiration_confusion():
    """R-DKRC bỏ sót ít hơn 2 ca high và thừa 1 FP so với chỉ hô hấp:
    hô hấp FN=2, FP=1, đúng 26/29."""
    fn = 2
    fp = we_confusion()["fp"] - 1
    correct = RETAINED - fn - fp
    sens = Fraction(HIGH_WE - fn, HIGH_WE)
    spec = Fraction((RETAINED - HIGH_WE) - fp, RETAINED - HIGH_WE)
    return {"fn": fn, "fp": fp, "correct": correct,
            "ba": (sens + spec) / 2}


def wo_confusion_possibilities():
    """Mọi (high, low, fn, fp) khớp đúng 27/29 và BA làm tròn 93,33%."""
    out = []
    for high in range(1, RETAINED):
        low = RETAINED - high
        for fn in range(3):
            fp = 2 - fn
            if fn <= high and fp <= low:
                ba = (Fraction(high - fn, high)
                      + Fraction(low - fp, low)) / 2
                if round(float(ba) * 100, 2) == 93.33:
                    out.append((high, low, fn, fp))
    return out


def wilson_interval(k, n, z=1.959964):
    p = k / n
    d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return centre - half, centre + half


def sensitivity_lower_bound_19_of_19():
    """Cận dưới 95% một phía cho độ nhạy khi bắt 19/19."""
    return 0.05 ** (1 / HIGH_WE)


def accuracy_bounds_if_dropped_counted():
    """Nếu 15 người bị QC loại đều sai / đều đúng ở một điều kiện."""
    return (Fraction(CORRECT_PER_CONDITION, RECRUITED),
            Fraction(CORRECT_PER_CONDITION + dropped(), RECRUITED))
