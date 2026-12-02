"""Đối chiếu Kỹ năng 1 (Decision Tree trên KNIME) bằng Python scikit-learn.

Chạy (từ bất kỳ đâu):  python 01_phanloai/python/doi_chieu_sklearn.py
Đầu ra:  ../ketqua/python_*.csv, ../ketqua/so_sanh_knime_python.csv, ../hinh/07-09_python_*.png
"""

import json
import platform
import time
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # chỉ ghi file ảnh, không mở cửa sổ
import matplotlib.pyplot as plt
import pandas as pd
import sklearn
from sklearn.metrics import (
    accuracy_score,
    cohen_kappa_score,
    confusion_matrix,
    precision_recall_fscore_support,
    roc_auc_score,
    roc_curve,
)
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree

# ---------- Đường dẫn ----------
THU_MUC_KN1 = Path(__file__).resolve().parent.parent  # 01_phanloai/
FILE_DU_LIEU = THU_MUC_KN1.parent / "98_data" / "hotel_bookings_clean.csv"
KET_QUA = THU_MUC_KN1 / "ketqua"
HINH = THU_MUC_KN1 / "hinh"

# ---------- Tham số: giữ giống workflow KNIME ----------
NHAN = "is_canceled"
BIEN_SO = [
    "lead_time", "previous_cancellations", "total_of_special_requests",
    "required_car_parking_spaces", "adr", "is_repeated_guest",
]
BIEN_DINH_DANH = [
    "hotel", "deposit_type", "market_segment",
    "customer_type", "distribution_channel", "season",
]
TY_LE_KIEM_TRA = 0.30
SEED = 42
MIN_SO_LUOT_O_LA = 500  # tương ứng "Min number records per node" của KNIME

# Hai cấu hình: (1) chỉ giới hạn cỡ lá; (2) thêm giới hạn 20 lá cho bằng cây KNIME sau MDL
CAU_HINH = {
    "sklearn_min_la_500": dict(criterion="gini", min_samples_leaf=MIN_SO_LUOT_O_LA,
                               random_state=SEED),
    "sklearn_20_la": dict(criterion="gini", min_samples_leaf=MIN_SO_LUOT_O_LA,
                          max_leaf_nodes=20, random_state=SEED),
}
MO_HINH_VE_CAY = "sklearn_20_la"

# ---------- Kiểu biểu đồ ----------
MAU_SERIES = ["#257de0", "#f47230"]
MAU_CHU, MAU_CHU_PHU, MAU_LUOI = "#191919", "#666666", "#e6e6e6"


# ---------- Dữ liệu ----------
def doc_du_lieu():
    """[KNIME: CSV Reader + Number to String + Column Filter]
    Đọc CSV, giữ 12 biến + nhãn, mã hóa one-hot biến định danh (sklearn cần đầu vào dạng số)."""
    df = pd.read_csv(FILE_DU_LIEU)
    X = pd.get_dummies(df[BIEN_SO + BIEN_DINH_DANH], columns=BIEN_DINH_DANH,
                       prefix_sep="=", dtype=int)
    y = df[NHAN].astype(int)
    return X, y


def chia_du_lieu(X, y):
    """[KNIME: Table Partitioner] Chia 70/30, phân tầng theo nhãn, seed 42."""
    return train_test_split(X, y, test_size=TY_LE_KIEM_TRA,
                            stratify=y, random_state=SEED)


# ---------- Mô hình Decision Tree ----------
def huan_luyen_cay_quyet_dinh(X_train, y_train, tham_so):
    """[KNIME: Decision Tree Learner]
    Tạo cây quyết định với tham số trong CAU_HINH, học trên tập huấn luyện.
    Trả về (mô hình, số giây huấn luyện)."""
    mo_hinh = DecisionTreeClassifier(**tham_so)  # cây quyết định của scikit-learn
    bat_dau = time.perf_counter()
    mo_hinh.fit(X_train, y_train)
    return mo_hinh, time.perf_counter() - bat_dau


def danh_gia(mo_hinh, X_test, y_test):
    """[KNIME: Decision Tree Predictor + Scorer + ROC Curve]
    Dự đoán tập kiểm tra, tính ma trận nhầm lẫn, các chỉ số và AUC."""
    du_doan = mo_hinh.predict(X_test)
    xac_suat = mo_hinh.predict_proba(X_test)[:, 1]
    p, r, f1, ho_tro = precision_recall_fscore_support(y_test, du_doan, labels=[0, 1])
    return {
        "ma_tran": confusion_matrix(y_test, du_doan, labels=[0, 1]),
        "precision": p, "recall": r, "f1": f1, "ho_tro": ho_tro,
        "accuracy": accuracy_score(y_test, du_doan),
        "kappa": cohen_kappa_score(y_test, du_doan),
        "auc": roc_auc_score(y_test, xac_suat),
        "xac_suat": xac_suat,
        "so_la": mo_hinh.get_n_leaves(),
        "do_sau": mo_hinh.get_depth(),
    }


def muc_quan_trong_theo_bien(mo_hinh, ten_cot):
    """Cộng độ quan trọng các cột one-hot về biến gốc (vd. deposit_type=Non Refund -> deposit_type)."""
    s = pd.Series(mo_hinh.feature_importances_, index=ten_cot)
    return s.groupby(s.index.str.split("=").str[0]).sum().sort_values(ascending=False)


# ---------- Bảng kết quả ----------
def bang_chi_so(ten, kq):
    """Bảng chỉ số cùng định dạng với ketqua/chi_so.csv của KNIME."""
    tn, fp, fn, tp = kq["ma_tran"].ravel()
    dong = []
    for lop, (TP, FP, TN, FN) in {0: (tn, fn, tp, fp), 1: (tp, fp, tn, fn)}.items():
        dong.append({
            "mo_hinh": ten, "lop": str(lop), "TP": TP, "FP": FP, "TN": TN, "FN": FN,
            "so_luot_thuc": kq["ho_tro"][lop],
            "precision": kq["precision"][lop], "recall": kq["recall"][lop],
            "specificity": TN / (TN + FP), "f1": kq["f1"][lop],
        })
    dong.append({"mo_hinh": ten, "lop": "Overall", "so_luot_thuc": kq["ma_tran"].sum(),
                 "accuracy": kq["accuracy"], "cohen_kappa": kq["kappa"], "auc": kq["auc"]})
    # Int64 giữ số nguyên dù dòng Overall để trống
    return pd.DataFrame(dong).astype({c: "Int64" for c in ("TP", "FP", "TN", "FN")})


def bang_ma_tran(ten, kq):
    """Ma trận nhầm lẫn dạng dài: thực tế, dự đoán, số lượt."""
    m = kq["ma_tran"]
    return pd.DataFrame([{"mo_hinh": ten, "thuc_te": i, "du_doan": j, "so_luot": m[i, j]}
                         for i in (0, 1) for j in (0, 1)])


def doc_chi_so_knime():
    """Lấy chỉ số KNIME từ ketqua/chi_so.csv (không gõ tay số)."""
    k = pd.read_csv(KET_QUA / "chi_so.csv", dtype={"lop": str}).set_index("lop")
    return {
        "accuracy": k.loc["Overall", "accuracy"], "cohen_kappa": k.loc["Overall", "cohen_kappa"],
        "auc": k.loc["Overall", "auc"],
        "precision_huy": k.loc["1", "precision"], "recall_huy": k.loc["1", "recall"],
        "f1_huy": k.loc["1", "f1"], "recall_khong_huy": k.loc["0", "recall"],
    }


def bang_so_sanh(knime, ket_qua_python, thoi_gian):
    """Ghép KNIME và các mô hình Python vào một bảng so sánh."""
    cot = {"knime_5_12": knime}
    for ten, kq in ket_qua_python.items():
        cot[ten] = {
            "accuracy": kq["accuracy"], "cohen_kappa": kq["kappa"], "auc": kq["auc"],
            "precision_huy": kq["precision"][1], "recall_huy": kq["recall"][1],
            "f1_huy": kq["f1"][1], "recall_khong_huy": kq["recall"][0],
            "so_la": kq["so_la"], "do_sau": kq["do_sau"],
            "thoi_gian_huan_luyen_giay": thoi_gian[ten],
        }
    return pd.DataFrame(cot).round(4)


# ---------- Biểu đồ ----------
def dinh_dang_truc(ax):
    """Trục gọn: bỏ viền trên/phải, lưới nhạt, chữ xám."""
    for canh in ("top", "right"):
        ax.spines[canh].set_visible(False)
    for canh in ("left", "bottom"):
        ax.spines[canh].set_color(MAU_CHU_PHU)
    ax.tick_params(colors=MAU_CHU_PHU, labelsize=9)
    ax.grid(color=MAU_LUOI, linewidth=0.8)
    ax.set_axisbelow(True)


def ve_roc(y_test, ket_qua, duong_dan):
    """ROC của các cấu hình sklearn, kèm đường ngẫu nhiên."""
    fig, ax = plt.subplots(figsize=(6.5, 5.5))
    for mau, (ten, kq) in zip(MAU_SERIES, ket_qua.items()):
        fpr, tpr, _ = roc_curve(y_test, kq["xac_suat"])
        ax.plot(fpr, tpr, color=mau, linewidth=2, label=f"{ten} (AUC = {kq['auc']:.3f})")
    ax.plot([0, 1], [0, 1], color=MAU_CHU_PHU, linestyle="--", linewidth=1.2,
            label="Ngẫu nhiên (AUC = 0.500)")
    dinh_dang_truc(ax)
    ax.set_xlabel("Tỷ lệ dương tính giả (1 − specificity)", color=MAU_CHU_PHU)
    ax.set_ylabel("Tỷ lệ dương tính thật (recall lớp hủy)", color=MAU_CHU_PHU)
    ax.set_title("ROC – Decision Tree scikit-learn, tập kiểm tra", color=MAU_CHU, loc="left")
    ax.legend(frameon=False, loc="lower right", fontsize=9, labelcolor=MAU_CHU)
    luu_hinh(fig, duong_dan)


def ve_muc_quan_trong(muc_quan_trong, duong_dan):
    """Cột ngang: độ quan trọng (giảm Gini) theo biến gốc."""
    s = muc_quan_trong.sort_values()
    fig, ax = plt.subplots(figsize=(6.5, 4.5))
    ax.barh(s.index, s.values, color=MAU_SERIES[0], height=0.6)
    for y, v in enumerate(s.values):
        ax.text(v + 0.005, y, f"{v:.3f}", va="center", fontsize=8, color=MAU_CHU)
    dinh_dang_truc(ax)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("Độ quan trọng (tổng giảm Gini, chuẩn hóa = 1)", color=MAU_CHU_PHU)
    ax.set_title(f"Mức quan trọng đặc trưng – {MO_HINH_VE_CAY}", color=MAU_CHU, loc="left")
    luu_hinh(fig, duong_dan)


def ve_cay(mo_hinh, ten_cot, duong_dan, so_tang=3):
    """Vẽ các tầng đầu của cây sklearn."""
    fig, ax = plt.subplots(figsize=(16, 7))
    plot_tree(mo_hinh, max_depth=so_tang, feature_names=list(ten_cot),
              class_names=["0", "1"], filled=False, impurity=False,
              proportion=False, fontsize=8, ax=ax)
    ax.set_title(f"Cây {MO_HINH_VE_CAY} – {so_tang} tầng đầu", color=MAU_CHU, loc="left")
    luu_hinh(fig, duong_dan)


def luu_hinh(fig, duong_dan):
    fig.tight_layout()
    fig.savefig(duong_dan, dpi=200, facecolor="white")
    plt.close(fig)


# ---------- Ghi file ----------
def ghi_thong_tin_chay(X_train, X_test, thoi_gian, duong_dan):
    """Lưu môi trường và tham số để tái lập."""
    thong_tin = {
        "ngay_chay": time.strftime("%Y-%m-%d %H:%M"),
        "python": platform.python_version(), "scikit_learn": sklearn.__version__,
        "pandas": pd.__version__, "he_dieu_hanh": platform.platform(),
        "so_dong_huan_luyen": len(X_train), "so_dong_kiem_tra": len(X_test),
        "so_cot_sau_one_hot": X_train.shape[1],
        "cau_hinh": CAU_HINH, "thoi_gian_huan_luyen_giay": thoi_gian,
    }
    duong_dan.write_text(json.dumps(thong_tin, ensure_ascii=False, indent=2, default=str),
                         encoding="utf-8")


def main():
    X, y = doc_du_lieu()
    X_train, X_test, y_train, y_test = chia_du_lieu(X, y)

    mo_hinh, ket_qua, thoi_gian = {}, {}, {}
    for ten, tham_so in CAU_HINH.items():
        mo_hinh[ten], thoi_gian[ten] = huan_luyen_cay_quyet_dinh(X_train, y_train, tham_so)
        ket_qua[ten] = danh_gia(mo_hinh[ten], X_test, y_test)

    pd.concat([bang_chi_so(t, kq) for t, kq in ket_qua.items()]).round(4) \
        .to_csv(KET_QUA / "python_chi_so.csv", index=False)
    pd.concat([bang_ma_tran(t, kq) for t, kq in ket_qua.items()]) \
        .to_csv(KET_QUA / "python_ma_tran_nham_lan.csv", index=False)

    quan_trong = muc_quan_trong_theo_bien(mo_hinh[MO_HINH_VE_CAY], X.columns)
    quan_trong.round(4).rename("do_quan_trong").to_csv(
        KET_QUA / "python_muc_quan_trong.csv", index_label="bien")

    so_sanh = bang_so_sanh(doc_chi_so_knime(), ket_qua, thoi_gian)
    so_sanh.to_csv(KET_QUA / "so_sanh_knime_python.csv", index_label="chi_so")
    ghi_thong_tin_chay(X_train, X_test, thoi_gian, KET_QUA / "python_thong_tin_chay.json")

    ve_cay(mo_hinh[MO_HINH_VE_CAY], X.columns, HINH / "07_python_cay.png")
    ve_roc(y_test, ket_qua, HINH / "08_python_roc.png")
    ve_muc_quan_trong(quan_trong, HINH / "09_python_muc_quan_trong.png")

    print(so_sanh.to_string())
    print("\nĐộ quan trọng:\n", quan_trong.round(4).to_string())


if __name__ == "__main__":
    main()
