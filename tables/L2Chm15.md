# L2Chm15 开关角策略逐表分析

族 `L2Chm15`（电平 L2，CHMPWM，角数 N=7，脉冲数 K=15）共 131 条分支：复现 26 条，表外 105 条。

族的定义为相同电平、相同方法（SHE/CHM）与相同开关角数。每条分支仅在其真实有解 m 区间内分析，不外延拓；不连续处按段记录。分段明细见 `../analysis/analysis_segments.csv`，逐点磁链与谐波指标见 `../analysis/analysis_flux.csv`，均以 `file` 列关联 `../index.csv`。

## 族内开关角表对照

下表按文件名顺序列出本族各分支的关键量。同名族内不同后缀对应方程的不同解分支，其角度初值、有解区间与分段结构由此表客观呈现。

| 开关角表 | 类别 | s₀ | 有解 m 区间 | 点数 | 段数 | Ne 范围 | 圆度中位 | WTHD 中位 |
|---|---|---:|---|---:|---:|---|---:|---:|
| `L2Chm15Default.csv` | VVVF | 0 | [1.198, 1.220] | 23 | 1 | 8–8 | 0.968 | 0.0100 |
| `L2Chm15Alt1.csv` | VVVF | 0 | [1.039, 1.066] | 28 | 1 | 8–8 | 0.946 | 0.0342 |
| `L2Chm15Alt2.csv` | VVVF | 2 | [0.991, 1.217] | 227 | 2 | 7–8 | 0.962 | 0.0211 |
| `L2Chm15Alt3.csv` | VVVF | 0 | [0.925, 1.213] | 289 | 3 | 6–8 | 0.962 | 0.0187 |
| `L2Chm15Alt4.csv` | VVVF | 0 | [0.621, 1.206] | 586 | 3 | 7–8 | 0.952 | 0.0355 |
| `L2Chm15Alt5.csv` | VVVF | 2 | [0.898, 1.208] | 311 | 3 | 6–8 | 0.957 | 0.0175 |
| `L2Chm15Alt6.csv` | VVVF | 2 | [0.288, 1.187] | 900 | 5 | 6–8 | 0.944 | 0.0395 |
| `L2Chm15Alt7.csv` | VVVF | 2 | [0.108, 1.181] | 1069 | 9 | 5–8 | 0.932 | 0.0553 |
| `L2Chm15Alt8.csv` | VVVF | 2 | [0.319, 1.189] | 859 | 24 | 6–8 | 0.943 | 0.0615 |
| `L2Chm15Alt9.csv` | VVVF | 0 | [0.071, 1.169] | 1089 | 7 | 6–8 | 0.944 | 0.0576 |
| `L2Chm15Alt10.csv` | VVVF | 0 | [0.454, 1.175] | 722 | 4 | 6–8 | 0.946 | 0.0329 |
| `L2Chm15Alt11.csv` | VVVF | 0 | [0.020, 1.169] | 1150 | 5 | 5–8 | 0.902 | 0.0456 |
| `L2Chm15Alt12.csv` | VVVF | 0 | [0.060, 1.174] | 1115 | 6 | 4–8 | 0.942 | 0.0430 |
| `L2Chm15Alt13.csv` | VVVF | 0 | [0.061, 1.184] | 1124 | 5 | 6–8 | 0.922 | 0.0405 |
| `L2Chm15Alt14.csv` | VVVF | 2 | [0.021, 1.162] | 1142 | 6 | 5–8 | 0.923 | 0.0349 |
| `L2Chm15Alt15.csv` | VVVF | 2 | [0.022, 1.177] | 1156 | 3 | 6–8 | 0.901 | 0.0337 |
| `L2Chm15Alt16.csv` | VVVF | 2 | [0.022, 1.158] | 1137 | 5 | 6–8 | 0.932 | 0.0347 |
| `L2Chm15Alt17.csv` | VVVF | 0 | [0.021, 0.918] | 898 | 3 | 6–8 | 0.914 | 0.0487 |
| `L2Chm15Alt18.csv` | VVVF | 2 | [0.021, 1.132] | 1112 | 10 | 5–8 | 0.920 | 0.0535 |
| `L2Chm15Alt19.csv` | VVVF | 0 | [0.022, 0.983] | 962 | 1 | 8–8 | 0.899 | 0.0395 |
| `L2Chm15Alt20.csv` | VVVF | 0 | [0.234, 1.129] | 896 | 5 | 5–8 | 0.912 | 0.0350 |
| `L2Chm15Alt21.csv` | VVVF | 0 | [0.030, 1.110] | 1080 | 6 | 5–8 | 0.885 | 0.0415 |
| `L2Chm15Alt22.csv` | VVVF | 0 | [0.020, 1.140] | 1120 | 4 | 6–8 | 0.900 | 0.0333 |
| `L2Chm15Alt23.csv` | VVVF | 2 | [0.022, 1.160] | 1139 | 8 | 4–8 | 0.866 | 0.0457 |
| `L2Chm15Alt7.1.csv` | 衍生 | 2 | [0.022, 1.148] | 1125 | 13 | 3–8 | 0.918 | 0.0806 |
| `L2Chm15Alt13.1.csv` | 衍生 | 0 | [0.022, 1.144] | 1123 | 6 | 3–8 | 0.876 | 0.0728 |
| `L2Chm15Alt12.1.csv` | 衍生 | 0 | [0.058, 1.172] | 1030 | 13 | 5–8 | 0.940 | 0.0502 |
| `L2Chm15Alt13.2.csv` | 衍生 | 0 | [0.022, 1.129] | 1103 | 7 | 3–8 | 0.762 | 0.0952 |
| `L2Chm15Alt16.1.csv` | 衍生 | 2 | [0.022, 1.127] | 1106 | 5 | 4–8 | 0.877 | 0.0763 |
| `L2Chm15Alt9.1.csv` | 复现分支 | 0 | [0.076, 1.169] | 1088 | 8 | 6–8 | 0.944 | 0.0597 |
| `L2Chm15Alt14.1.csv` | 衍生 | 2 | [0.022, 1.109] | 1088 | 7 | 5–8 | 0.886 | 0.0481 |
| `L2Chm15Alt11.1.csv` | 衍生 | 0 | [0.025, 1.111] | 1087 | 5 | 5–8 | 0.868 | 0.0562 |
| `L2Chm15Alt8.1.csv` | 衍生 | 2 | [0.127, 1.177] | 1051 | 3 | 6–8 | 0.923 | 0.0717 |
| `L2Chm15Alt18.1.csv` | 衍生 | 2 | [0.022, 1.057] | 1036 | 5 | 5–8 | 0.842 | 0.0570 |
| `L2Chm15Alt17.1.csv` | 衍生 | 0 | [0.133, 1.156] | 1024 | 6 | 5–8 | 0.919 | 0.0434 |
| `L2Chm15Alt16.2.csv` | 衍生 | 2 | [0.115, 1.132] | 1018 | 4 | 6–8 | 0.911 | 0.0421 |
| `L2Chm15Alt12.2.csv` | 衍生 | 0 | [0.145, 1.159] | 1015 | 2 | 7–8 | 0.927 | 0.0507 |
| `L2Chm15Alt9.2.csv` | 衍生 | 0 | [0.259, 1.174] | 916 | 2 | 7–8 | 0.852 | 0.0580 |
| `L2Chm15Alt13.3.csv` | 衍生 | 0 | [0.324, 1.199] | 876 | 3 | 6–8 | 0.900 | 0.0368 |
| `L2Chm15Alt8.2.csv` | 衍生 | 2 | [0.318, 1.178] | 861 | 66 | 6–8 | 0.938 | 0.0596 |
| `L2Chm15Alt13.4.csv` | 衍生 | 0 | [0.324, 1.182] | 858 | 3 | 7–8 | 0.934 | 0.0354 |
| `L2Chm15Alt9.3.csv` | 衍生 | 0 | [0.259, 1.097] | 839 | 1 | 8–8 | 0.868 | 0.0620 |
| `L2Chm15Alt6.1.csv` | 衍生 | 2 | [0.232, 1.068] | 837 | 3 | 7–8 | 0.917 | 0.0570 |
| `L2Chm15Alt6.2.csv` | 衍生 | 2 | [0.371, 1.169] | 799 | 4 | 6–8 | 0.906 | 0.0481 |
| `L2Chm15Alt13.5.csv` | 衍生 | 0 | [0.400, 1.175] | 776 | 2 | 7–8 | 0.862 | 0.0599 |
| `L2Chm15Alt11.2.csv` | 衍生 | 0 | [0.037, 0.761] | 721 | 8 | 5–8 | 0.830 | 0.0728 |
| `L2Chm15Alt11.3.csv` | 衍生 | 0 | [0.460, 1.184] | 725 | 2 | 7–8 | 0.913 | 0.0371 |
| `L2Chm15Alt6.3.csv` | 衍生 | 2 | [0.528, 1.178] | 651 | 4 | 6–8 | 0.922 | 0.0331 |
| `L2Chm15Alt8.3.csv` | 衍生 | 0 | [0.456, 1.098] | 643 | 1 | 8–8 | 0.942 | 0.0415 |
| `L2Chm15Alt4.1.csv` | 衍生 | 0 | [0.621, 1.207] | 587 | 2 | 7–8 | 0.936 | 0.0389 |
| `L2Chm15Alt12.3.csv` | 衍生 | 0 | [0.585, 1.145] | 561 | 3 | 7–8 | 0.882 | 0.0399 |
| `L2Chm15Alt11.4.csv` | 衍生 | 0 | [0.613, 1.034] | 410 | 6 | 7–8 | 0.874 | 0.0439 |
| `L2Chm15Alt15.1.csv` | 衍生 | 2 | [0.779, 1.177] | 399 | 3 | 6–8 | 0.894 | 0.0379 |
| `L2Chm15Alt11.5.csv` | 衍生 | 0 | [0.023, 0.378] | 356 | 4 | 5–8 | 0.730 | 0.1056 |
| `L2Chm15Alt18.2.csv` | 衍生 | 2 | [0.030, 0.355] | 325 | 19 | 3–7 | 0.696 | 0.1312 |
| `L2Chm15Alt17.2.csv` | 复现分支 | 0 | [0.901, 1.156] | 254 | 7 | 6–8 | 0.921 | 0.0221 |
| `L2Chm15Alt19.1.csv` | 衍生 | 0 | [0.130, 0.290] | 161 | 2 | 6–7 | 0.690 | 0.1175 |
| `L2Chm15Alt13.6.csv` | 衍生 | 0 | [0.787, 0.863] | 77 | 1 | 8–8 | 0.845 | 0.0648 |
| `L2Chm15Alt18.3.csv` | 衍生 | 2 | [0.020, 1.058] | 1039 | 5 | 5–8 | 0.848 | 0.0561 |
| `L2Chm15Alt16.3.csv` | 衍生 | 2 | [0.020, 1.128] | 1109 | 6 | 3–8 | 0.871 | 0.0808 |
| `L2Chm15Alt16.4.csv` | 衍生 | 2 | [0.020, 1.133] | 1114 | 8 | 3–8 | 0.904 | 0.0547 |
| `L2Chm15Alt7.2.csv` | 衍生 | 2 | [0.026, 1.182] | 1157 | 6 | 5–8 | 0.933 | 0.0534 |
| `L2Chm15Alt6.4.csv` | 衍生 | 2 | [0.022, 1.187] | 1166 | 7 | 4–8 | 0.941 | 0.0552 |
| `L2Chm15Alt8.4.csv` | 衍生 | 2 | [0.020, 1.176] | 1157 | 6 | 5–8 | 0.917 | 0.0965 |
| `L2Chm15Alt6.5.csv` | 衍生 | 2 | [0.025, 1.067] | 1043 | 7 | 3–8 | 0.914 | 0.0820 |
| `L2Chm15Alt15.2.csv` | 衍生 | 2 | [0.020, 1.178] | 1159 | 3 | 6–8 | 0.901 | 0.0337 |
| `L2Chm15Alt8.5.csv` | 衍生 | 2 | [0.037, 1.188] | 1152 | 6 | 5–8 | 0.946 | 0.0542 |
| `L2Chm15Alt18.4.csv` | 衍生 | 2 | [0.020, 1.182] | 1163 | 6 | 5–8 | 0.923 | 0.0462 |
| `L2Chm15Alt14.2.csv` | 衍生 | 2 | [0.020, 1.185] | 1166 | 7 | 5–8 | 0.888 | 0.0415 |
| `L2Chm15Alt7.3.csv` | 衍生 | 2 | [0.020, 1.148] | 1129 | 8 | 3–8 | 0.920 | 0.0692 |
| `L2Chm15Alt6.6.csv` | 衍生 | 2 | [0.371, 1.169] | 799 | 4 | 6–8 | 0.906 | 0.0481 |
| `L2Chm15Alt14.3.csv` | 衍生 | 2 | [0.020, 0.828] | 809 | 4 | 4–7 | 0.866 | 0.0598 |
| `L2Chm15Alt5.1.csv` | 衍生 | 2 | [0.142, 1.185] | 1044 | 5 | 6–8 | 0.946 | 0.0478 |
| `L2Chm15Alt14.4.csv` | 衍生 | 2 | [0.020, 1.163] | 1144 | 6 | 5–8 | 0.924 | 0.0349 |
| `L2Chm15Alt16.5.csv` | 衍生 | 2 | [0.020, 1.158] | 1139 | 5 | 6–8 | 0.932 | 0.0348 |
| `L2Chm15Alt14.5.csv` | 衍生 | 2 | [0.020, 1.112] | 1093 | 5 | 5–8 | 0.886 | 0.0457 |
| `L2Chm15Alt14.6.csv` | 衍生 | 2 | [0.020, 1.232] | 1209 | 10 | 3–8 | 0.933 | 0.0397 |
| `L2Chm15Alt23.1.csv` | 衍生 | 2 | [0.020, 1.271] | 1249 | 9 | 2–8 | 0.866 | 0.0456 |
| `L2Chm15Alt5.2.csv` | 衍生 | 2 | [0.125, 1.221] | 1097 | 7 | 5–8 | 0.946 | 0.0512 |
| `L2Chm15Alt8.6.csv` | 衍生 | 2 | [0.037, 1.179] | 1143 | 6 | 5–8 | 0.936 | 0.0543 |
| `L2Chm15Alt15.3.csv` | 衍生 | 2 | [0.779, 0.809] | 31 | 2 | 7–8 | 0.845 | 0.0703 |
| `L2Chm15Alt6.7.csv` | 衍生 | 2 | [0.041, 1.181] | 1141 | 7 | 4–8 | 0.905 | 0.0564 |
| `L2Chm15Alt15.4.csv` | 衍生 | 2 | [0.779, 1.176] | 398 | 3 | 6–8 | 0.894 | 0.0380 |
| `L2Chm15Alt14.7.csv` | 衍生 | 2 | [0.020, 1.130] | 1111 | 7 | 4–8 | 0.921 | 0.0466 |
| `L2Chm15Alt15.5.csv` | 衍生 | 2 | [0.770, 1.161] | 392 | 4 | 6–8 | 0.912 | 0.0291 |
| `L2Chm15Alt7.4.csv` | 衍生 | 2 | [1.094, 1.188] | 95 | 1 | 7–7 | 0.953 | 0.0171 |
| `L2Chm15Alt13.7.csv` | 衍生 | 0 | [0.020, 1.130] | 1111 | 7 | 3–8 | 0.752 | 0.0980 |
| `L2Chm15Alt9.4.csv` | 衍生 | 0 | [0.020, 0.236] | 217 | 4 | 4–7 | 0.748 | 0.1332 |
| `L2Chm15Alt11.6.csv` | 衍生 | 0 | [0.020, 0.702] | 683 | 4 | 5–8 | 0.825 | 0.0758 |
| `L2Chm15Alt17.3.csv` | 衍生 | 0 | [0.020, 0.920] | 901 | 3 | 6–8 | 0.914 | 0.0487 |
| `L2Chm15Alt21.1.csv` | 衍生 | 0 | [0.020, 1.157] | 1138 | 6 | 5–8 | 0.885 | 0.0407 |
| `L2Chm15Alt20.1.csv` | 衍生 | 0 | [0.020, 1.056] | 1037 | 7 | 3–8 | 0.850 | 0.0523 |
| `L2Chm15Alt19.2.csv` | 衍生 | 0 | [0.020, 0.984] | 965 | 1 | 8–8 | 0.899 | 0.0395 |
| `L2Chm15Alt12.4.csv` | 衍生 | 0 | [0.020, 1.172] | 1153 | 5 | 5–8 | 0.942 | 0.0443 |
| `L2Chm15Alt11.7.csv` | 衍生 | 0 | [0.020, 1.113] | 1094 | 5 | 5–8 | 0.869 | 0.0556 |
| `L2Chm15Alt13.8.csv` | 衍生 | 0 | [0.020, 1.145] | 1126 | 6 | 3–8 | 0.876 | 0.0729 |
| `L2Chm15Alt9.5.csv` | 衍生 | 0 | [0.020, 1.176] | 1157 | 6 | 4–8 | 0.880 | 0.0628 |
| `L2Chm15Alt17.4.csv` | 衍生 | 0 | [0.128, 1.205] | 1078 | 6 | 5–8 | 0.920 | 0.0435 |
| `L2Chm15Alt12.5.csv` | 衍生 | 0 | [0.020, 1.157] | 1138 | 5 | 5–8 | 0.906 | 0.0457 |
| `L2Chm15Alt12.6.csv` | 衍生 | 0 | [0.020, 1.158] | 1139 | 8 | 2–8 | 0.915 | 0.0767 |
| `L2Chm15Alt11.8.csv` | 衍生 | 0 | [0.020, 1.170] | 1151 | 5 | 5–8 | 0.902 | 0.0456 |
| `L2Chm15Alt17.5.csv` | 衍生 | 0 | [0.020, 0.996] | 977 | 5 | 5–8 | 0.856 | 0.0583 |
| `L2Chm15Alt13.9.csv` | 衍生 | 0 | [0.316, 1.200] | 885 | 3 | 6–8 | 0.899 | 0.0370 |
| `L2Chm15Alt22.1.csv` | 衍生 | 0 | [0.020, 1.142] | 1123 | 4 | 6–8 | 0.900 | 0.0337 |
| `L2Chm15Alt13.10.csv` | 衍生 | 0 | [0.020, 1.185] | 1166 | 5 | 6–8 | 0.922 | 0.0423 |
| `L2Chm15Alt12.7.csv` | 衍生 | 0 | [0.020, 1.169] | 1150 | 5 | 5–8 | 0.913 | 0.0457 |
| `L2Chm15Alt9.6.csv` | 衍生 | 0 | [0.020, 1.170] | 1151 | 6 | 4–8 | 0.941 | 0.0603 |
| `L2Chm15Alt9.7.csv` | 衍生 | 0 | [0.257, 1.175] | 919 | 2 | 7–8 | 0.852 | 0.0580 |
| `L2Chm15Alt13.11.csv` | 衍生 | 0 | [0.316, 1.179] | 864 | 2 | 7–8 | 0.934 | 0.0375 |
| `L2Chm15Alt13.12.csv` | 衍生 | 0 | [0.397, 1.176] | 780 | 2 | 7–8 | 0.862 | 0.0601 |
| `L2Chm15Alt9.8.csv` | 衍生 | 0 | [0.397, 1.176] | 780 | 2 | 7–8 | 0.914 | 0.0566 |
| `L2Chm15Alt13.13.csv` | 衍生 | 0 | [0.427, 1.182] | 756 | 3 | 7–8 | 0.933 | 0.0393 |
| `L2Chm15Alt12.8.csv` | 衍生 | 0 | [0.020, 1.173] | 1154 | 6 | 4–8 | 0.941 | 0.0435 |
| `L2Chm15Alt11.9.csv` | 衍生 | 0 | [0.434, 1.184] | 751 | 2 | 7–8 | 0.915 | 0.0381 |
| `L2Chm15Alt11.10.csv` | 衍生 | 0 | [0.434, 1.188] | 755 | 3 | 6–8 | 0.890 | 0.0382 |
| `L2Chm15Alt10.1.csv` | 衍生 | 0 | [0.041, 1.161] | 1121 | 7 | 3–8 | 0.936 | 0.0526 |
| `L2Chm15Alt19.3.csv` | 衍生 | 0 | [0.608, 1.181] | 574 | 4 | 6–8 | 0.905 | 0.0297 |
| `L2Chm15Alt20.2.csv` | 衍生 | 0 | [0.020, 1.227] | 1208 | 9 | 4–8 | 0.910 | 0.0393 |
| `L2Chm15Alt12.9.csv` | 衍生 | 0 | [0.580, 1.146] | 567 | 3 | 7–8 | 0.882 | 0.0400 |
| `L2Chm15Alt9.9.csv` | 衍生 | 0 | [0.257, 1.205] | 949 | 4 | 5–8 | 0.890 | 0.0506 |
| `L2Chm15Alt13.14.csv` | 衍生 | 0 | [0.788, 0.995] | 208 | 2 | 7–8 | 0.839 | 0.0566 |
| `L2Chm15Alt11.11.csv` | 衍生 | 0 | [0.700, 1.037] | 338 | 2 | 7–8 | 0.879 | 0.0400 |
| `L2Chm15Alt17.6.csv` | 衍生 | 0 | [0.904, 1.217] | 314 | 4 | 5–8 | 0.922 | 0.0212 |
| `L2Chm15Alt8.7.csv` | 衍生 | 0 | [0.029, 1.098] | 1070 | 4 | 5–8 | 0.931 | 0.0634 |
| `L2Chm15Alt11.12.csv` | 衍生 | 0 | [0.931, 1.122] | 192 | 2 | 7–8 | 0.921 | 0.0272 |
| `L2Chm15Alt13.15.csv` | 衍生 | 0 | [1.028, 1.145] | 118 | 1 | 7–7 | 0.901 | 0.0315 |
| `L2Chm15Alt13.16.csv` | 衍生 | 0 | [1.028, 1.143] | 116 | 2 | 6–7 | 0.892 | 0.0327 |
| `L2Chm15Alt3.1.csv` | 衍生 | 0 | [1.090, 1.203] | 114 | 2 | 7–8 | 0.954 | 0.0125 |
| `L2Chm15Alt1.1.csv` | 衍生 | 0 | [1.039, 1.206] | 168 | 2 | 7–8 | 0.938 | 0.0193 |
| `L2Chm15Alt4.2.csv` | 衍生 | 0 | [0.622, 1.206] | 585 | 2 | 7–8 | 0.936 | 0.0389 |
| `L2Chm15Alt19.4.csv` | 衍生 | 0 | [0.976, 1.160] | 185 | 2 | 7–8 | 0.918 | 0.0224 |

---

### L2Chm15Default.csv

![L2Chm15Default 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Default.png)

（同图另存于 [`figs_vvvf/L2Chm15Default.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Default.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜L2Chm15Default。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[1.198, 1.220]（23 点）；来源 global:table。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.44°。主段 m∈[1.198, 1.220]，Ne=8，α∈[2.60°, 27.11°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.198, 1.205] | 0.965 | 0.035 | 0.000 | 0.0099 |
| [1.206, 1.213] | 0.967 | 0.033 | 0.000 | 0.0101 |
| [1.214, 1.220] | 0.970 | 0.031 | 0.000 | 0.0109 |

结论：m 由 1.198 增至 1.220 时，圆度由 0.965 基本不变至 0.970，纹波由 0.035 变为 0.031。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt1.csv

![L2Chm15Alt1 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt1.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt1.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt1.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜L2Chm15Alt1。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[1.039, 1.066]（28 点）；来源 global:table。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.12°。主段 m∈[1.039, 1.066]，Ne=8，α∈[3.66°, 34.89°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.039, 1.048] | 0.943 | 0.059 | 0.085 | 0.0363 |
| [1.049, 1.057] | 0.948 | 0.053 | 0.087 | 0.0341 |
| [1.058, 1.066] | 0.949 | 0.052 | 0.084 | 0.0321 |

结论：m 由 1.039 增至 1.066 时，圆度由 0.943 基本不变至 0.949，纹波由 0.059 变为 0.052。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt2.csv

![L2Chm15Alt2 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt2.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt2.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt2.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜L2Chm15Alt2。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.991, 1.217]（227 点）；来源 global:table。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.02°。主段 m∈[0.991, 1.172]，Ne=8，α∈[2.86°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.991, 1.066] | 0.954 | 0.046 | 0.146 | 0.0405 |
| [1.072, 1.147] | 0.961 | 0.039 | 0.082 | 0.0212 |
| [1.153, 1.217] | 0.967 | 0.033 | 0.026 | 0.0099 |

结论：m 由 0.991 增至 1.217 时，圆度由 0.954 升高至 0.967，纹波由 0.046 变为 0.033。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt3.csv

![L2Chm15Alt3 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt3.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt3.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt3.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜L2Chm15Alt3。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.925, 1.213]（289 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.14°。主段 m∈[0.925, 1.176]，Ne=8，α∈[2.28°, 86.22°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.925, 1.021] | 0.959 | 0.041 | 0.207 | 0.0321 |
| [1.028, 1.124] | 0.961 | 0.040 | 0.118 | 0.0188 |
| [1.131, 1.213] | 0.963 | 0.038 | 0.035 | 0.0104 |

结论：m 由 0.925 增至 1.213 时，圆度由 0.959 基本不变至 0.963，纹波由 0.041 变为 0.038。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt4.csv

![L2Chm15Alt4 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt4.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt4.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt4.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜L2Chm15Alt4。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.621, 1.206]（586 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×1、angle_jump×1），最大相邻角跃变 1.02°。主段 m∈[0.621, 1.172]，Ne=8，α∈[2.41°, 51.62°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.621, 0.831] | 0.945 | 0.057 | 0.372 | 0.0620 |
| [0.846, 1.056] | 0.952 | 0.049 | 0.211 | 0.0346 |
| [1.071, 1.206] | 0.956 | 0.045 | 0.048 | 0.0136 |

结论：m 由 0.621 增至 1.206 时，圆度由 0.945 升高至 0.956，纹波由 0.057 变为 0.045。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt5.csv

![L2Chm15Alt5 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt5.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt5.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt5.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜L2Chm15Alt5。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.898, 1.208]（311 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.17°。主段 m∈[0.898, 1.097]，Ne=8，α∈[2.68°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.898, 1.009] | 0.955 | 0.046 | 0.226 | 0.0274 |
| [1.017, 1.104] | 0.957 | 0.044 | 0.131 | 0.0174 |
| [1.112, 1.208] | 0.957 | 0.044 | 0.051 | 0.0116 |

结论：m 由 0.898 增至 1.208 时，圆度由 0.955 基本不变至 0.957，纹波由 0.046 变为 0.044。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt6.csv

![L2Chm15Alt6 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt6.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt6.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt6.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜L2Chm15Alt6。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.288, 1.187]（900 点）；来源 global:table。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.04°。主段 m∈[0.352, 1.133]，Ne=8，α∈[1.02°, 88.97°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.288, 0.541] | 0.937 | 0.065 | 0.671 | 0.0678 |
| [0.564, 0.910] | 0.945 | 0.057 | 0.389 | 0.0396 |
| [0.933, 1.187] | 0.952 | 0.049 | 0.110 | 0.0156 |

结论：m 由 0.288 增至 1.187 时，圆度由 0.937 升高至 0.952，纹波由 0.065 变为 0.049。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt7.csv

![L2Chm15Alt7 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt7.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt7.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt7.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜L2Chm15Alt7。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.108, 1.181]（1069 点）；来源 global:multistart。
- 分段：9 段（不连续成因 Ne_change×4、angle_jump×3、angle_jump+Ne_change×1），最大相邻角跃变 1.63°。主段 m∈[0.268, 1.119]，Ne=8，α∈[1.81°, 88.66°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.108, 0.304] | 0.903 | 0.102 | 0.821 | 0.0840 |
| [0.332, 0.797] | 0.930 | 0.072 | 0.529 | 0.0543 |
| [0.825, 1.181] | 0.946 | 0.056 | 0.147 | 0.0197 |

结论：m 由 0.108 增至 1.181 时，圆度由 0.903 升高至 0.946，纹波由 0.102 变为 0.056。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt8.csv

![L2Chm15Alt8 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt8.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt8.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt8.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜L2Chm15Alt8。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.319, 1.189]（859 点）；来源 global:multistart。
- 分段：24 段（不连续成因 Ne_change×21、angle_jump×2），最大相邻角跃变 1.25°。主段 m∈[0.492, 1.131]，Ne=8，α∈[1.51°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.319, 0.468] | 0.937 | 0.065 | 0.676 | 0.0709 |
| [0.469, 0.727] | 0.939 | 0.064 | 0.542 | 0.0574 |
| [0.749, 1.189] | 0.953 | 0.048 | 0.183 | 0.0227 |

结论：m 由 0.319 增至 1.189 时，圆度由 0.937 升高至 0.953，纹波由 0.065 变为 0.048。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt9.csv

![L2Chm15Alt9 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt9.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt9.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt9.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜L2Chm15Alt9。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.071, 1.169]（1089 点）；来源 global:table。
- 分段：7 段（不连续成因 Ne_change×3、angle_jump×3），最大相邻角跃变 0.18°。主段 m∈[0.241, 1.135]，Ne=8，α∈[1.00°, 57.89°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.071, 0.304] | 0.902 | 0.104 | 0.842 | 0.0863 |
| [0.332, 0.778] | 0.944 | 0.058 | 0.542 | 0.0565 |
| [0.806, 1.169] | 0.945 | 0.056 | 0.163 | 0.0231 |

结论：m 由 0.071 增至 1.169 时，圆度由 0.902 升高至 0.945，纹波由 0.104 变为 0.056。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt10.csv

![L2Chm15Alt10 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt10.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt10.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt10.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜L2Chm15Alt10。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.454, 1.175]（722 点）；来源 global:table。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 1.34°。主段 m∈[0.514, 1.141]，Ne=8，α∈[1.56°, 87.29°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.454, 0.694] | 0.937 | 0.065 | 0.532 | 0.0494 |
| [0.712, 0.971] | 0.947 | 0.055 | 0.318 | 0.0322 |
| [0.990, 1.175] | 0.949 | 0.053 | 0.103 | 0.0158 |

结论：m 由 0.454 增至 1.175 时，圆度由 0.937 升高至 0.949，纹波由 0.065 变为 0.053。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt11.csv

![L2Chm15Alt11 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt11.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt11.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt11.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜L2Chm15Alt11。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.169]（1150 点）；来源 global:table。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.04°。主段 m∈[0.108, 1.074]，Ne=8，α∈[7.21°, 59.31°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.314] | 0.867 | 0.140 | 0.880 | 0.0677 |
| [0.344, 0.786] | 0.900 | 0.103 | 0.532 | 0.0450 |
| [0.815, 1.169] | 0.924 | 0.079 | 0.172 | 0.0239 |

结论：m 由 0.020 增至 1.169 时，圆度由 0.867 升高至 0.924，纹波由 0.140 变为 0.079。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt12.csv

![L2Chm15Alt12 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt12.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt12.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt12.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜L2Chm15Alt12。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.060, 1.174]（1115 点）；来源 global:table。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.01°。主段 m∈[0.290, 1.102]，Ne=8，α∈[1.09°, 88.41°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.060, 0.290] | 0.929 | 0.074 | 0.846 | 0.0640 |
| [0.317, 0.774] | 0.941 | 0.061 | 0.552 | 0.0422 |
| [0.802, 1.174] | 0.945 | 0.056 | 0.177 | 0.0182 |

结论：m 由 0.060 增至 1.174 时，圆度由 0.929 升高至 0.945，纹波由 0.074 变为 0.056。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt13.csv

![L2Chm15Alt13 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt13.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt13.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt13.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜L2Chm15Alt13。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.061, 1.184]（1124 点）；来源 global:table。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.06°。主段 m∈[0.242, 1.115]，Ne=8，α∈[1.00°, 73.73°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.061, 0.406] | 0.906 | 0.098 | 0.813 | 0.0630 |
| [0.435, 0.867] | 0.922 | 0.081 | 0.460 | 0.0398 |
| [0.896, 1.184] | 0.931 | 0.072 | 0.122 | 0.0205 |

结论：m 由 0.061 增至 1.184 时，圆度由 0.906 升高至 0.931，纹波由 0.098 变为 0.072。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt14.csv

![L2Chm15Alt14 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt14.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt14.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt14.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜L2Chm15Alt14。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.021, 1.162]（1142 点）；来源 global:table。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.03°。主段 m∈[0.266, 1.056]，Ne=8，α∈[8.38°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.021, 0.313] | 0.913 | 0.092 | 0.866 | 0.0532 |
| [0.342, 0.810] | 0.923 | 0.081 | 0.529 | 0.0345 |
| [0.840, 1.162] | 0.931 | 0.072 | 0.172 | 0.0191 |

结论：m 由 0.021 增至 1.162 时，圆度由 0.913 升高至 0.931，纹波由 0.092 变为 0.072。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt15.csv

![L2Chm15Alt15 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt15.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt15.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt15.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜L2Chm15Alt15。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 1.177]（1156 点）；来源 global:multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.02°。主段 m∈[0.022, 1.052]，Ne=8，α∈[9.58°, 88.23°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.436] | 0.887 | 0.120 | 0.812 | 0.0506 |
| [0.466, 0.880] | 0.902 | 0.103 | 0.445 | 0.0333 |
| [0.910, 1.177] | 0.921 | 0.082 | 0.139 | 0.0215 |

结论：m 由 0.022 增至 1.177 时，圆度由 0.887 升高至 0.921，纹波由 0.120 变为 0.082。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt16.csv

![L2Chm15Alt16 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt16.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt16.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt16.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜L2Chm15Alt16。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 1.158]（1137 点）；来源 global:multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.02°。主段 m∈[0.243, 1.045]，Ne=8，α∈[1.00°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.342] | 0.913 | 0.093 | 0.852 | 0.0527 |
| [0.371, 0.808] | 0.932 | 0.071 | 0.520 | 0.0349 |
| [0.837, 1.158] | 0.934 | 0.068 | 0.177 | 0.0198 |

结论：m 由 0.022 增至 1.158 时，圆度由 0.913 升高至 0.934，纹波由 0.093 变为 0.068。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt17.csv

![L2Chm15Alt17 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt17.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt17.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt17.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜L2Chm15Alt17。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.021, 0.918]（898 点）；来源 global:table。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.02°。主段 m∈[0.185, 0.918]，Ne=8，α∈[1.00°, 82.85°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.021, 0.251] | 0.895 | 0.112 | 0.882 | 0.0609 |
| [0.274, 0.596] | 0.915 | 0.088 | 0.638 | 0.0482 |
| [0.619, 0.918] | 0.917 | 0.087 | 0.356 | 0.0342 |

结论：m 由 0.021 增至 0.918 时，圆度由 0.895 升高至 0.917，纹波由 0.112 变为 0.087。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt18.csv

![L2Chm15Alt18 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt18.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt18.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt18.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜L2Chm15Alt18。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.021, 1.132]（1112 点）；来源 global:table。
- 分段：10 段（不连续成因 Ne_change×5、angle_jump×2、angle_jump+Ne_change×2），最大相邻角跃变 0.02°。主段 m∈[0.173, 1.069]，Ne=8，α∈[1.31°, 88.25°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.021, 0.248] | 0.877 | 0.132 | 0.890 | 0.0773 |
| [0.277, 0.761] | 0.917 | 0.086 | 0.565 | 0.0527 |
| [0.790, 1.132] | 0.928 | 0.075 | 0.186 | 0.0257 |

结论：m 由 0.021 增至 1.132 时，圆度由 0.877 升高至 0.928，纹波由 0.132 变为 0.075。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt19.csv

![L2Chm15Alt19 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt19.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt19.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt19.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜L2Chm15Alt19。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 0.983]（962 点）；来源 global:multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.04°。主段 m∈[0.022, 0.983]，Ne=8，α∈[8.83°, 83.90°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.342] | 0.887 | 0.120 | 0.852 | 0.0526 |
| [0.366, 0.662] | 0.897 | 0.108 | 0.573 | 0.0391 |
| [0.687, 0.983] | 0.904 | 0.101 | 0.299 | 0.0286 |

结论：m 由 0.022 增至 0.983 时，圆度由 0.887 升高至 0.904，纹波由 0.120 变为 0.101。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt20.csv

![L2Chm15Alt20 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt20.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt20.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt20.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜L2Chm15Alt20。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.234, 1.129]（896 点）；来源 global:table。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.06°。主段 m∈[0.280, 1.111]，Ne=8，α∈[1.74°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.234, 0.555] | 0.916 | 0.088 | 0.692 | 0.0482 |
| [0.578, 0.922] | 0.913 | 0.092 | 0.399 | 0.0346 |
| [0.945, 1.129] | 0.907 | 0.098 | 0.137 | 0.0249 |

结论：m 由 0.234 增至 1.129 时，圆度由 0.916 基本不变至 0.907，纹波由 0.088 变为 0.098。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt21.csv

![L2Chm15Alt21 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt21.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt21.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt21.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜L2Chm15Alt21。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.030, 1.110]（1080 点）；来源 global:table。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.65°。主段 m∈[0.220, 0.989]，Ne=8，α∈[9.83°, 88.90°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.030, 0.362] | 0.862 | 0.146 | 0.838 | 0.0566 |
| [0.389, 0.832] | 0.885 | 0.120 | 0.503 | 0.0410 |
| [0.860, 1.110] | 0.900 | 0.106 | 0.189 | 0.0281 |

结论：m 由 0.030 增至 1.110 时，圆度由 0.862 升高至 0.900，纹波由 0.146 变为 0.106。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt22.csv

![L2Chm15Alt22 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt22.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt22.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt22.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜L2Chm15Alt22。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.140]（1120 点）；来源 global:table。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.09°。主段 m∈[0.280, 1.033]，Ne=8，α∈[8.80°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.336] | 0.890 | 0.116 | 0.854 | 0.0455 |
| [0.365, 0.767] | 0.898 | 0.107 | 0.542 | 0.0335 |
| [0.795, 1.140] | 0.904 | 0.101 | 0.212 | 0.0253 |

结论：m 由 0.020 增至 1.140 时，圆度由 0.890 升高至 0.904，纹波由 0.116 变为 0.101。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt23.csv

![L2Chm15Alt23 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt23.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt23.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt23.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜L2Chm15Alt23。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 1.160]（1139 点）；来源 global:table。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 0.05°。主段 m∈[0.166, 0.957]，Ne=8，α∈[60.90°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.372] | 0.867 | 0.147 | 0.852 | 0.0534 |
| [0.401, 0.868] | 0.866 | 0.148 | 0.497 | 0.0458 |
| [0.897, 1.160] | 0.866 | 0.147 | 0.175 | 0.0433 |

结论：m 由 0.022 增至 1.160 时，圆度由 0.867 基本不变至 0.866，纹波由 0.147 变为 0.147。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt7.1.csv（数据文件 L2Chm15Alt24.csv）

![L2Chm15Alt24 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt24.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 1.148]（1125 点）；来源 global:multistart。
- 分段：13 段（不连续成因 Ne_change×9、angle_jump+Ne_change×2、angle_jump×1），最大相邻角跃变 2.31°。主段 m∈[0.114, 0.948]，Ne=8，α∈[1.16°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.114] | 0.766 | 0.280 | 0.903 | 0.1332 |
| [0.139, 0.686] | 0.917 | 0.088 | 0.540 | 0.0844 |
| [0.715, 1.148] | 0.927 | 0.076 | 0.146 | 0.0307 |

结论：m 由 0.022 增至 1.148 时，圆度由 0.766 升高至 0.927，纹波由 0.280 变为 0.076。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt13.1.csv（数据文件 L2Chm15Alt25.csv）

![L2Chm15Alt25 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt25.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 1.144]（1123 点）；来源 global:multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.04°。主段 m∈[0.073, 1.030]，Ne=8，α∈[1.01°, 62.94°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.252] | 0.777 | 0.259 | 0.865 | 0.1322 |
| [0.280, 0.741] | 0.876 | 0.132 | 0.457 | 0.0723 |
| [0.770, 1.144] | 0.910 | 0.094 | 0.158 | 0.0302 |

结论：m 由 0.022 增至 1.144 时，圆度由 0.777 升高至 0.910，纹波由 0.259 变为 0.094。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt12.1.csv（数据文件 L2Chm15Alt26.csv）

![L2Chm15Alt26 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt26.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.058, 1.172]（1030 点）；来源 global:multistart。
- 分段：13 段（不连续成因 angle_jump×7、Ne_change×4、angle_jump+Ne_change×1），最大相邻角跃变 0.29°。主段 m∈[0.324, 1.109]，Ne=8，α∈[1.00°, 88.22°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.058, 0.262] | 0.880 | 0.128 | 0.879 | 0.0676 |
| [0.297, 0.697] | 0.936 | 0.067 | 0.621 | 0.0487 |
| [0.723, 1.172] | 0.946 | 0.056 | 0.214 | 0.0216 |

结论：m 由 0.058 增至 1.172 时，圆度由 0.880 升高至 0.946，纹波由 0.128 变为 0.056。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt13.2.csv（数据文件 L2Chm15Alt27.csv）

![L2Chm15Alt27 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt27.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 1.129]（1103 点）；来源 global:multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.35°。主段 m∈[0.031, 1.001]，Ne=8，α∈[1.32°, 65.22°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.337] | 0.505 | 0.675 | 0.682 | 0.2224 |
| [0.366, 0.789] | 0.754 | 0.278 | 0.189 | 0.0947 |
| [0.818, 1.129] | 0.874 | 0.134 | 0.059 | 0.0415 |

结论：m 由 0.022 增至 1.129 时，圆度由 0.505 升高至 0.874，纹波由 0.675 变为 0.134。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt16.1.csv（数据文件 L2Chm15Alt28.csv）

![L2Chm15Alt28 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt28.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 1.127]（1106 点）；来源 global:multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.10°。主段 m∈[0.031, 0.917]，Ne=8，α∈[1.01°, 86.65°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.333] | 0.678 | 0.439 | 0.683 | 0.2096 |
| [0.362, 0.787] | 0.875 | 0.135 | 0.257 | 0.0787 |
| [0.815, 1.127] | 0.908 | 0.096 | 0.094 | 0.0318 |

结论：m 由 0.022 增至 1.127 时，圆度由 0.678 升高至 0.908，纹波由 0.439 变为 0.096。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt9.1.csv（数据文件 L2Chm15Alt29.csv）

![L2Chm15Alt29 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt29.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt29.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt29.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜L2Chm15Alt29。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.076, 1.169]（1088 点）；来源 global:multistart。
- 分段：8 段（不连续成因 Ne_change×4、angle_jump×3），最大相邻角跃变 0.08°。主段 m∈[0.241, 1.135]，Ne=8，α∈[1.00°, 57.89°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.076, 0.277] | 0.903 | 0.102 | 0.851 | 0.0870 |
| [0.304, 0.750] | 0.944 | 0.058 | 0.565 | 0.0587 |
| [0.778, 1.169] | 0.945 | 0.056 | 0.174 | 0.0240 |

结论：m 由 0.076 增至 1.169 时，圆度由 0.903 升高至 0.945，纹波由 0.102 变为 0.056。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt14.1.csv（数据文件 L2Chm15Alt30.csv）

![L2Chm15Alt30 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt30.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 1.109]（1088 点）；来源 global:multistart。
- 分段：7 段（不连续成因 Ne_change×4、angle_jump×2），最大相邻角跃变 0.03°。主段 m∈[0.390, 1.004]，Ne=8，α∈[11.80°, 87.70°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.272] | 0.854 | 0.163 | 0.898 | 0.0632 |
| [0.300, 0.690] | 0.886 | 0.123 | 0.559 | 0.0474 |
| [0.718, 1.109] | 0.905 | 0.101 | 0.199 | 0.0288 |

结论：m 由 0.022 增至 1.109 时，圆度由 0.854 升高至 0.905，纹波由 0.163 变为 0.101。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt11.1.csv（数据文件 L2Chm15Alt31.csv）

![L2Chm15Alt31 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt31.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.025, 1.111]（1087 点）；来源 global:multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.04°。主段 m∈[0.174, 1.054]，Ne=8，α∈[10.14°, 58.96°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.025, 0.331] | 0.839 | 0.170 | 0.861 | 0.0752 |
| [0.359, 0.776] | 0.868 | 0.138 | 0.525 | 0.0554 |
| [0.804, 1.111] | 0.897 | 0.108 | 0.180 | 0.0339 |

结论：m 由 0.025 增至 1.111 时，圆度由 0.839 升高至 0.897，纹波由 0.170 变为 0.108。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt8.1.csv（数据文件 L2Chm15Alt32.csv）

![L2Chm15Alt32 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt32.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.127, 1.177]（1051 点）；来源 global:multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.05°。主段 m∈[0.127, 1.097]，Ne=8，α∈[1.32°, 88.14°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.127, 0.503] | 0.888 | 0.119 | 0.534 | 0.1610 |
| [0.530, 0.907] | 0.925 | 0.078 | 0.239 | 0.0706 |
| [0.934, 1.177] | 0.946 | 0.055 | 0.071 | 0.0210 |

结论：m 由 0.127 增至 1.177 时，圆度由 0.888 升高至 0.946，纹波由 0.119 变为 0.055。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt18.1.csv（数据文件 L2Chm15Alt33.csv）

![L2Chm15Alt33 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt33.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 1.057]（1036 点）；来源 global:multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.03°。主段 m∈[0.087, 0.906]，Ne=8，α∈[1.17°, 87.12°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.260] | 0.801 | 0.221 | 0.861 | 0.0881 |
| [0.287, 0.685] | 0.842 | 0.171 | 0.517 | 0.0574 |
| [0.712, 1.057] | 0.908 | 0.096 | 0.237 | 0.0319 |

结论：m 由 0.022 增至 1.057 时，圆度由 0.801 升高至 0.908，纹波由 0.221 变为 0.096。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt17.1.csv（数据文件 L2Chm15Alt34.csv）

![L2Chm15Alt34 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt34.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.133, 1.156]（1024 点）；来源 global:multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.90°。主段 m∈[0.182, 0.679]，Ne=7，α∈[1.11°, 88.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.133, 0.447] | 0.915 | 0.089 | 0.784 | 0.0676 |
| [0.474, 0.841] | 0.919 | 0.084 | 0.427 | 0.0439 |
| [0.867, 1.156] | 0.923 | 0.080 | 0.115 | 0.0234 |

结论：m 由 0.133 增至 1.156 时，圆度由 0.915 基本不变至 0.923，纹波由 0.089 变为 0.080。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt16.2.csv（数据文件 L2Chm15Alt35.csv）

![L2Chm15Alt35 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt35.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.115, 1.132]（1018 点）；来源 global:multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.02°。主段 m∈[0.116, 1.009]，Ne=8，α∈[1.00°, 88.57°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.115, 0.454] | 0.887 | 0.120 | 0.699 | 0.0742 |
| [0.480, 0.845] | 0.910 | 0.095 | 0.378 | 0.0424 |
| [0.871, 1.132] | 0.925 | 0.078 | 0.147 | 0.0221 |

结论：m 由 0.115 增至 1.132 时，圆度由 0.887 升高至 0.925，纹波由 0.120 变为 0.078。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt12.2.csv（数据文件 L2Chm15Alt36.csv）

![L2Chm15Alt36 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt36.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.145, 1.159]（1015 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.03°。主段 m∈[0.145, 1.053]，Ne=8，α∈[1.21°, 88.55°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.145, 0.483] | 0.901 | 0.105 | 0.624 | 0.0947 |
| [0.509, 0.847] | 0.927 | 0.076 | 0.334 | 0.0511 |
| [0.873, 1.159] | 0.938 | 0.063 | 0.123 | 0.0215 |

结论：m 由 0.145 增至 1.159 时，圆度由 0.901 升高至 0.938，纹波由 0.105 变为 0.063。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt9.2.csv（数据文件 L2Chm15Alt37.csv）

![L2Chm15Alt37 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt37.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.259, 1.174]（916 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.03°。主段 m∈[0.259, 1.112]，Ne=8，α∈[2.39°, 57.25°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.259, 0.564] | 0.764 | 0.267 | 0.459 | 0.0898 |
| [0.587, 0.892] | 0.848 | 0.167 | 0.118 | 0.0579 |
| [0.915, 1.174] | 0.912 | 0.092 | 0.000 | 0.0280 |

结论：m 由 0.259 增至 1.174 时，圆度由 0.764 升高至 0.912，纹波由 0.267 变为 0.092。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt13.3.csv（数据文件 L2Chm15Alt38.csv）

![L2Chm15Alt38 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt38.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.324, 1.199]（876 点）；来源 global:multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.05°。主段 m∈[0.324, 1.135]，Ne=8，α∈[1.56°, 77.23°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.324, 0.638] | 0.882 | 0.128 | 0.530 | 0.0607 |
| [0.660, 0.974] | 0.906 | 0.099 | 0.230 | 0.0361 |
| [0.997, 1.199] | 0.931 | 0.071 | 0.049 | 0.0195 |

结论：m 由 0.324 增至 1.199 时，圆度由 0.882 升高至 0.931，纹波由 0.128 变为 0.071。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt8.2.csv（数据文件 L2Chm15Alt39.csv）

![L2Chm15Alt39 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt39.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.318, 1.178]（861 点）；来源 global:multistart。
- 分段：66 段（不连续成因 Ne_change×65），最大相邻角跃变 2.67°。主段 m∈[0.574, 1.121]，Ne=8，α∈[1.85°, 88.65°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.318, 0.492] | 0.938 | 0.065 | 0.666 | 0.0696 |
| [0.493, 0.537] | 0.941 | 0.061 | 0.564 | 0.0595 |
| [0.538, 1.178] | 0.941 | 0.061 | 0.291 | 0.0373 |

结论：m 由 0.318 增至 1.178 时，圆度由 0.938 基本不变至 0.941，纹波由 0.065 变为 0.061。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt13.4.csv（数据文件 L2Chm15Alt40.csv）

![L2Chm15Alt40 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt40.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.324, 1.182]（858 点）；来源 global:multistart。
- 分段：3 段（不连续成因 Ne_change×1、angle_jump×1），最大相邻角跃变 0.66°。主段 m∈[0.324, 1.127]，Ne=8，α∈[1.56°, 77.23°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.324, 0.631] | 0.915 | 0.089 | 0.576 | 0.0606 |
| [0.653, 0.961] | 0.934 | 0.068 | 0.322 | 0.0348 |
| [0.983, 1.182] | 0.943 | 0.059 | 0.085 | 0.0166 |

结论：m 由 0.324 增至 1.182 时，圆度由 0.915 升高至 0.943，纹波由 0.089 变为 0.059。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt9.3.csv（数据文件 L2Chm15Alt41.csv）

![L2Chm15Alt41 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt41.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.259, 1.097]（839 点）；来源 global:multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.03°。主段 m∈[0.259, 1.097]，Ne=8，α∈[2.20°, 57.24°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.259, 0.538] | 0.766 | 0.265 | 0.521 | 0.0907 |
| [0.559, 0.817] | 0.866 | 0.148 | 0.292 | 0.0609 |
| [0.839, 1.097] | 0.916 | 0.089 | 0.135 | 0.0333 |

结论：m 由 0.259 增至 1.097 时，圆度由 0.766 升高至 0.916，纹波由 0.265 变为 0.089。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt6.1.csv（数据文件 L2Chm15Alt42.csv）

![L2Chm15Alt42 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt42.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.232, 1.068]（837 点）；来源 global:multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.04°。主段 m∈[0.271, 0.798]，Ne=8，α∈[1.02°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.232, 0.489] | 0.916 | 0.088 | 0.603 | 0.0922 |
| [0.510, 0.798] | 0.909 | 0.096 | 0.358 | 0.0563 |
| [0.799, 1.068] | 0.929 | 0.074 | 0.178 | 0.0311 |

结论：m 由 0.232 增至 1.068 时，圆度由 0.916 升高至 0.929，纹波由 0.088 变为 0.074。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt6.2.csv（数据文件 L2Chm15Alt43.csv）

![L2Chm15Alt43 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt43.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.371, 1.169]（799 点）；来源 global:multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.02°。主段 m∈[0.371, 0.663]，Ne=7，α∈[11.93°, 88.37°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.371, 0.663] | 0.881 | 0.130 | 0.441 | 0.0741 |
| [0.664, 0.903] | 0.905 | 0.102 | 0.192 | 0.0478 |
| [0.923, 1.169] | 0.920 | 0.083 | 0.014 | 0.0263 |

结论：m 由 0.371 增至 1.169 时，圆度由 0.881 升高至 0.920，纹波由 0.130 变为 0.083。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt13.5.csv（数据文件 L2Chm15Alt44.csv）

![L2Chm15Alt44 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt44.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.400, 1.175]（776 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.05°。主段 m∈[0.400, 1.095]，Ne=8，α∈[4.40°, 63.41°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.400, 0.658] | 0.841 | 0.176 | 0.261 | 0.1053 |
| [0.678, 0.936] | 0.864 | 0.146 | 0.068 | 0.0590 |
| [0.956, 1.175] | 0.914 | 0.090 | 0.000 | 0.0275 |

结论：m 由 0.400 增至 1.175 时，圆度由 0.841 升高至 0.914，纹波由 0.176 变为 0.090。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt11.2.csv（数据文件 L2Chm15Alt45.csv）

![L2Chm15Alt45 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt45.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.037, 0.761]（721 点）；来源 global:multistart。
- 分段：8 段（不连续成因 Ne_change×3、angle_jump+Ne_change×2、angle_jump×2），最大相邻角跃变 1.89°。主段 m∈[0.130, 0.740]，Ne=8，α∈[13.85°, 58.95°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.037, 0.184] | 0.753 | 0.283 | 0.873 | 0.0900 |
| [0.203, 0.498] | 0.821 | 0.196 | 0.627 | 0.0729 |
| [0.516, 0.761] | 0.864 | 0.144 | 0.395 | 0.0526 |

结论：m 由 0.037 增至 0.761 时，圆度由 0.753 升高至 0.864，纹波由 0.283 变为 0.144。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt11.3.csv（数据文件 L2Chm15Alt46.csv）

![L2Chm15Alt46 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt46.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.460, 1.184]（725 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.04°。主段 m∈[0.460, 1.111]，Ne=8，α∈[5.99°, 56.45°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.460, 0.701] | 0.882 | 0.123 | 0.489 | 0.0564 |
| [0.719, 0.961] | 0.914 | 0.089 | 0.291 | 0.0371 |
| [0.979, 1.184] | 0.941 | 0.061 | 0.099 | 0.0194 |

结论：m 由 0.460 增至 1.184 时，圆度由 0.882 升高至 0.941，纹波由 0.123 变为 0.061。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt6.3.csv（数据文件 L2Chm15Alt47.csv）

![L2Chm15Alt47 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt47.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.528, 1.178]（651 点）；来源 global:multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.02°。主段 m∈[0.817, 1.112]，Ne=8，α∈[5.60°, 88.48°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.528, 0.778] | 0.904 | 0.102 | 0.444 | 0.0491 |
| [0.794, 0.994] | 0.923 | 0.081 | 0.225 | 0.0320 |
| [1.011, 1.178] | 0.946 | 0.055 | 0.055 | 0.0162 |

结论：m 由 0.528 增至 1.178 时，圆度由 0.904 升高至 0.946，纹波由 0.102 变为 0.055。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt8.3.csv（数据文件 L2Chm15Alt48.csv）

![L2Chm15Alt48 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt48.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.456, 1.098]（643 点）；来源 global:multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.20°。主段 m∈[0.456, 1.098]，Ne=8，α∈[1.16°, 79.46°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.456, 0.669] | 0.933 | 0.069 | 0.530 | 0.0581 |
| [0.686, 0.883] | 0.942 | 0.059 | 0.345 | 0.0408 |
| [0.900, 1.098] | 0.950 | 0.051 | 0.165 | 0.0235 |

结论：m 由 0.456 增至 1.098 时，圆度由 0.933 升高至 0.950，纹波由 0.069 变为 0.051。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt4.1.csv（数据文件 L2Chm15Alt49.csv）

![L2Chm15Alt49 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt49.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.621, 1.207]（587 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 1.41°。主段 m∈[0.621, 1.161]，Ne=8，α∈[2.41°, 51.62°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.621, 0.816] | 0.932 | 0.071 | 0.349 | 0.0630 |
| [0.831, 1.026] | 0.935 | 0.067 | 0.161 | 0.0382 |
| [1.041, 1.207] | 0.944 | 0.058 | 0.008 | 0.0179 |

结论：m 由 0.621 增至 1.207 时，圆度由 0.932 升高至 0.944，纹波由 0.071 变为 0.058。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt12.3.csv（数据文件 L2Chm15Alt50.csv）

![L2Chm15Alt50 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt50.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.585, 1.145]（561 点）；来源 global:multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.03°。主段 m∈[0.585, 0.865]，Ne=7，α∈[6.18°, 85.20°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.585, 0.786] | 0.849 | 0.162 | 0.333 | 0.0560 |
| [0.800, 0.972] | 0.883 | 0.124 | 0.174 | 0.0389 |
| [0.987, 1.145] | 0.913 | 0.091 | 0.045 | 0.0258 |

结论：m 由 0.585 增至 1.145 时，圆度由 0.849 升高至 0.913，纹波由 0.162 变为 0.091。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt11.4.csv（数据文件 L2Chm15Alt51.csv）

![L2Chm15Alt51 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt51.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.613, 1.034]（410 点）；来源 global:multistart。
- 分段：6 段（不连续成因 angle_jump×4、Ne_change×1），最大相邻角跃变 1.80°。主段 m∈[0.680, 0.870]，Ne=8，α∈[12.40°, 55.29°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.613, 0.719] | 0.867 | 0.140 | 0.400 | 0.0521 |
| [0.729, 0.871] | 0.872 | 0.136 | 0.286 | 0.0437 |
| [0.876, 1.034] | 0.890 | 0.116 | 0.183 | 0.0353 |

结论：m 由 0.613 增至 1.034 时，圆度由 0.867 升高至 0.890，纹波由 0.140 变为 0.116。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt15.1.csv（数据文件 L2Chm15Alt52.csv）

![L2Chm15Alt52 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt52.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.779, 1.177]（399 点）；来源 global:multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.07°。主段 m∈[0.779, 1.063]，Ne=8，α∈[7.26°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.779, 0.911] | 0.876 | 0.131 | 0.000 | 0.0609 |
| [0.921, 1.054] | 0.897 | 0.109 | 0.000 | 0.0382 |
| [1.063, 1.177] | 0.923 | 0.080 | 0.000 | 0.0233 |

结论：m 由 0.779 增至 1.177 时，圆度由 0.876 升高至 0.923，纹波由 0.131 变为 0.080。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt11.5.csv（数据文件 L2Chm15Alt53.csv）

![L2Chm15Alt53 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt53.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.023, 0.378]（356 点）；来源 global:multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.06°。主段 m∈[0.170, 0.378]，Ne=8，α∈[25.24°, 58.68°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.023, 0.141] | 0.704 | 0.337 | 0.908 | 0.1110 |
| [0.150, 0.241] | 0.729 | 0.309 | 0.784 | 0.1048 |
| [0.250, 0.378] | 0.747 | 0.285 | 0.667 | 0.0972 |

结论：m 由 0.023 增至 0.378 时，圆度由 0.704 升高至 0.747，纹波由 0.337 变为 0.285。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt18.2.csv（数据文件 L2Chm15Alt54.csv）

![L2Chm15Alt54 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt54.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.030, 0.355]（325 点）；来源 global:multistart。
- 分段：19 段（不连续成因 Ne_change×18），最大相邻角跃变 2.04°。主段 m∈[0.097, 0.355]，Ne=7，α∈[1.01°, 89.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.030, 0.066] | 0.722 | 0.341 | 0.917 | 0.1409 |
| [0.071, 0.180] | 0.737 | 0.317 | 0.831 | 0.1296 |
| [0.188, 0.355] | 0.708 | 0.344 | 0.647 | 0.1061 |

结论：m 由 0.030 增至 0.355 时，圆度由 0.722 降低至 0.708，纹波由 0.341 变为 0.344。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt17.2.csv（数据文件 L2Chm15Alt55.csv）

![L2Chm15Alt55 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt55.png)

（同图另存于 [`figs_vvvf/L2Chm15Alt55.png`](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_vvvf/L2Chm15Alt55.png)）

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜L2Chm15Alt55。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.901, 1.156]（254 点）；来源 global:table。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 1.73°。主段 m∈[0.901, 1.122]，Ne=8，α∈[6.03°, 82.34°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.901, 1.006] | 0.917 | 0.087 | 0.201 | 0.0265 |
| [1.013, 1.110] | 0.921 | 0.082 | 0.118 | 0.0220 |
| [1.117, 1.156] | 0.927 | 0.075 | 0.059 | 0.0195 |

结论：m 由 0.901 增至 1.156 时，圆度由 0.917 升高至 0.927，纹波由 0.087 变为 0.075。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt19.1.csv（数据文件 L2Chm15Alt56.csv）

![L2Chm15Alt56 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt56.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.130, 0.290]（161 点）；来源 global:multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.04°。主段 m∈[0.130, 0.259]，Ne=7，α∈[25.33°, 89.53°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.130, 0.183] | 0.670 | 0.399 | 0.767 | 0.1252 |
| [0.187, 0.240] | 0.684 | 0.377 | 0.700 | 0.1176 |
| [0.244, 0.290] | 0.698 | 0.356 | 0.649 | 0.1116 |

结论：m 由 0.130 增至 0.290 时，圆度由 0.670 升高至 0.698，纹波由 0.399 变为 0.356。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt13.6.csv（数据文件 L2Chm15Alt57.csv）

![L2Chm15Alt57 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt57.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.787, 0.863]（77 点）；来源 global:multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.38°。主段 m∈[0.787, 0.863]，Ne=8，α∈[6.82°, 79.29°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.787, 0.812] | 0.832 | 0.182 | 0.000 | 0.0693 |
| [0.814, 0.837] | 0.846 | 0.165 | 0.000 | 0.0646 |
| [0.839, 0.863] | 0.871 | 0.137 | 0.000 | 0.0601 |

结论：m 由 0.787 增至 0.863 时，圆度由 0.832 升高至 0.871，纹波由 0.182 变为 0.137。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt18.3.csv（数据文件 L2Chm15Alt58.csv）

![L2Chm15Alt58 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt58.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.058]（1039 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.03°。主段 m∈[0.087, 0.906]，Ne=8，α∈[1.17°, 87.12°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.286] | 0.797 | 0.228 | 0.849 | 0.0870 |
| [0.312, 0.712] | 0.847 | 0.166 | 0.496 | 0.0556 |
| [0.738, 1.058] | 0.910 | 0.094 | 0.230 | 0.0312 |

结论：m 由 0.020 增至 1.058 时，圆度由 0.797 升高至 0.910，纹波由 0.228 变为 0.094。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt16.3.csv（数据文件 L2Chm15Alt59.csv）

![L2Chm15Alt59 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt59.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.128]（1109 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.10°。主段 m∈[0.031, 0.917]，Ne=8，α∈[1.01°, 86.65°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.304] | 0.675 | 0.443 | 0.730 | 0.2241 |
| [0.332, 0.787] | 0.871 | 0.139 | 0.266 | 0.0815 |
| [0.815, 1.128] | 0.908 | 0.096 | 0.094 | 0.0318 |

结论：m 由 0.020 增至 1.128 时，圆度由 0.675 升高至 0.908，纹波由 0.443 变为 0.096。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt16.4.csv（数据文件 L2Chm15Alt60.csv）

![L2Chm15Alt60 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt60.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.133]（1114 点）；来源 augment:independent-multistart。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 0.03°。主段 m∈[0.116, 1.009]，Ne=8，α∈[1.00°, 88.57°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.219] | 0.859 | 0.153 | 0.883 | 0.0930 |
| [0.248, 0.733] | 0.904 | 0.101 | 0.509 | 0.0554 |
| [0.762, 1.133] | 0.922 | 0.081 | 0.172 | 0.0244 |

结论：m 由 0.020 增至 1.133 时，圆度由 0.859 升高至 0.922，纹波由 0.153 变为 0.081。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt7.2.csv（数据文件 L2Chm15Alt61.csv）

![L2Chm15Alt61 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt61.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.026, 1.182]（1157 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.03°。主段 m∈[0.268, 1.119]，Ne=8，α∈[1.81°, 88.66°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.026, 0.322] | 0.896 | 0.110 | 0.840 | 0.0854 |
| [0.352, 0.826] | 0.933 | 0.069 | 0.509 | 0.0524 |
| [0.855, 1.182] | 0.947 | 0.055 | 0.135 | 0.0187 |

结论：m 由 0.026 增至 1.182 时，圆度由 0.896 升高至 0.947，纹波由 0.110 变为 0.055。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt6.4.csv（数据文件 L2Chm15Alt62.csv）

![L2Chm15Alt62 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt62.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.022, 1.187]（1166 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.04°。主段 m∈[0.352, 1.133]，Ne=8，α∈[1.02°, 88.97°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.022, 0.350] | 0.906 | 0.102 | 0.847 | 0.0854 |
| [0.351, 0.798] | 0.941 | 0.061 | 0.532 | 0.0539 |
| [0.828, 1.187] | 0.951 | 0.050 | 0.145 | 0.0183 |

结论：m 由 0.022 增至 1.187 时，圆度由 0.906 升高至 0.951，纹波由 0.102 变为 0.050。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt8.4.csv（数据文件 L2Chm15Alt63.csv）

![L2Chm15Alt63 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt63.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.176]（1157 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.07°。主段 m∈[0.093, 1.097]，Ne=8，α∈[1.03°, 88.14°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.316] | 0.822 | 0.206 | 0.742 | 0.2267 |
| [0.346, 0.820] | 0.917 | 0.087 | 0.323 | 0.0962 |
| [0.849, 1.176] | 0.944 | 0.057 | 0.085 | 0.0253 |

结论：m 由 0.020 增至 1.176 时，圆度由 0.822 升高至 0.944，纹波由 0.206 变为 0.057。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt6.5.csv（数据文件 L2Chm15Alt64.csv）

![L2Chm15Alt64 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt64.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.025, 1.067]（1043 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.04°。主段 m∈[0.271, 0.798]，Ne=8，α∈[1.02°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.025, 0.238] | 0.895 | 0.114 | 0.853 | 0.1299 |
| [0.265, 0.639] | 0.914 | 0.090 | 0.535 | 0.0822 |
| [0.666, 1.067] | 0.923 | 0.081 | 0.222 | 0.0372 |

结论：m 由 0.025 增至 1.067 时，圆度由 0.895 升高至 0.923，纹波由 0.114 变为 0.081。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt15.2.csv（数据文件 L2Chm15Alt65.csv）

![L2Chm15Alt65 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt65.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.178]（1159 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.02°。主段 m∈[0.020, 1.052]，Ne=8，α∈[9.58°, 88.23°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.435] | 0.887 | 0.120 | 0.812 | 0.0507 |
| [0.465, 0.881] | 0.902 | 0.103 | 0.445 | 0.0333 |
| [0.910, 1.178] | 0.922 | 0.082 | 0.139 | 0.0215 |

结论：m 由 0.020 增至 1.178 时，圆度由 0.887 升高至 0.922，纹波由 0.120 变为 0.082。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt8.5.csv（数据文件 L2Chm15Alt66.csv）

![L2Chm15Alt66 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt66.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.037, 1.188]（1152 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.04°。主段 m∈[0.337, 1.131]，Ne=8，α∈[1.02°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.037, 0.337] | 0.921 | 0.084 | 0.825 | 0.0839 |
| [0.361, 0.833] | 0.947 | 0.055 | 0.507 | 0.0531 |
| [0.863, 1.188] | 0.953 | 0.048 | 0.136 | 0.0185 |

结论：m 由 0.037 增至 1.188 时，圆度由 0.921 升高至 0.953，纹波由 0.084 变为 0.048。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt18.4.csv（数据文件 L2Chm15Alt67.csv）

![L2Chm15Alt67 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt67.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.182]（1163 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.10°。主段 m∈[0.173, 1.069]，Ne=8，α∈[1.31°, 88.25°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.377] | 0.892 | 0.114 | 0.837 | 0.0721 |
| [0.407, 0.884] | 0.923 | 0.080 | 0.464 | 0.0453 |
| [0.913, 1.182] | 0.928 | 0.075 | 0.133 | 0.0225 |

结论：m 由 0.020 增至 1.182 时，圆度由 0.892 升高至 0.928，纹波由 0.114 变为 0.075。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt14.2.csv（数据文件 L2Chm15Alt68.csv）

![L2Chm15Alt68 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt68.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.185]（1166 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.10°。主段 m∈[0.320, 1.054]，Ne=8，α∈[10.85°, 87.98°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.348] | 0.879 | 0.132 | 0.850 | 0.0589 |
| [0.378, 0.856] | 0.890 | 0.119 | 0.488 | 0.0410 |
| [0.886, 1.185] | 0.920 | 0.083 | 0.138 | 0.0231 |

结论：m 由 0.020 增至 1.185 时，圆度由 0.879 升高至 0.920，纹波由 0.132 变为 0.083。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt7.3.csv（数据文件 L2Chm15Alt69.csv）

![L2Chm15Alt69 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt69.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.148]（1129 点）；来源 augment:independent-multistart。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 0.03°。主段 m∈[0.114, 0.948]，Ne=8，α∈[1.16°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.280] | 0.878 | 0.132 | 0.838 | 0.1281 |
| [0.309, 0.772] | 0.920 | 0.084 | 0.431 | 0.0686 |
| [0.800, 1.148] | 0.927 | 0.075 | 0.122 | 0.0278 |

结论：m 由 0.020 增至 1.148 时，圆度由 0.878 升高至 0.927，纹波由 0.132 变为 0.075。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt6.6.csv（数据文件 L2Chm15Alt70.csv）

![L2Chm15Alt70 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt70.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.371, 1.169]（799 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.02°。主段 m∈[0.371, 0.663]，Ne=7，α∈[11.93°, 88.37°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.371, 0.663] | 0.881 | 0.130 | 0.441 | 0.0741 |
| [0.664, 0.903] | 0.905 | 0.102 | 0.192 | 0.0478 |
| [0.923, 1.169] | 0.920 | 0.083 | 0.014 | 0.0263 |

结论：m 由 0.371 增至 1.169 时，圆度由 0.881 升高至 0.920，纹波由 0.130 变为 0.083。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt14.3.csv（数据文件 L2Chm15Alt71.csv）

![L2Chm15Alt71 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt71.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.828]（809 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.02°。主段 m∈[0.108, 0.828]，Ne=7，α∈[25.17°, 90.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.206] | 0.866 | 0.147 | 0.888 | 0.0753 |
| [0.227, 0.517] | 0.866 | 0.147 | 0.636 | 0.0595 |
| [0.537, 0.828] | 0.867 | 0.145 | 0.382 | 0.0464 |

结论：m 由 0.020 增至 0.828 时，圆度由 0.866 基本不变至 0.867，纹波由 0.147 变为 0.145。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt5.1.csv（数据文件 L2Chm15Alt72.csv）

![L2Chm15Alt72 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt72.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.142, 1.185]（1044 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.05°。主段 m∈[0.272, 0.842]，Ne=7，α∈[1.02°, 86.85°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.142, 0.489] | 0.931 | 0.072 | 0.747 | 0.0804 |
| [0.516, 0.864] | 0.945 | 0.057 | 0.403 | 0.0483 |
| [0.890, 1.185] | 0.951 | 0.051 | 0.094 | 0.0193 |

结论：m 由 0.142 增至 1.185 时，圆度由 0.931 升高至 0.951，纹波由 0.072 变为 0.051。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt14.4.csv（数据文件 L2Chm15Alt73.csv）

![L2Chm15Alt73 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt73.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.163]（1144 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.03°。主段 m∈[0.266, 1.056]，Ne=8，α∈[8.38°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.313] | 0.920 | 0.084 | 0.867 | 0.0532 |
| [0.342, 0.811] | 0.923 | 0.081 | 0.529 | 0.0345 |
| [0.840, 1.163] | 0.931 | 0.072 | 0.171 | 0.0191 |

结论：m 由 0.020 增至 1.163 时，圆度由 0.920 升高至 0.931，纹波由 0.084 变为 0.072。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt16.5.csv（数据文件 L2Chm15Alt74.csv）

![L2Chm15Alt74 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt74.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.158]（1139 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.02°。主段 m∈[0.243, 1.045]，Ne=8，α∈[1.00°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.340] | 0.920 | 0.085 | 0.853 | 0.0528 |
| [0.370, 0.807] | 0.932 | 0.071 | 0.522 | 0.0349 |
| [0.837, 1.158] | 0.934 | 0.068 | 0.177 | 0.0198 |

结论：m 由 0.020 增至 1.158 时，圆度由 0.920 升高至 0.934，纹波由 0.085 变为 0.068。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt14.5.csv（数据文件 L2Chm15Alt75.csv）

![L2Chm15Alt75 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt75.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.112]（1093 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.03°。主段 m∈[0.390, 1.004]，Ne=8，α∈[11.80°, 87.70°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.356] | 0.870 | 0.143 | 0.848 | 0.0608 |
| [0.384, 0.748] | 0.887 | 0.122 | 0.502 | 0.0449 |
| [0.776, 1.112] | 0.906 | 0.099 | 0.180 | 0.0276 |

结论：m 由 0.020 增至 1.112 时，圆度由 0.870 升高至 0.906，纹波由 0.143 变为 0.099。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt14.6.csv（数据文件 L2Chm15Alt76.csv）

![L2Chm15Alt76 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt76.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.232]（1209 点）；来源 augment:independent-multistart。
- 分段：10 段（不连续成因 Ne_change×9），最大相邻角跃变 0.38°。主段 m∈[0.270, 1.019]，Ne=8，α∈[1.06°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.360] | 0.906 | 0.100 | 0.852 | 0.0623 |
| [0.391, 0.949] | 0.933 | 0.070 | 0.456 | 0.0388 |
| [0.980, 1.232] | 0.935 | 0.067 | 0.085 | 0.0191 |

结论：m 由 0.020 增至 1.232 时，圆度由 0.906 升高至 0.935，纹波由 0.100 变为 0.067。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt23.1.csv（数据文件 L2Chm15Alt77.csv）

![L2Chm15Alt77 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt77.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.271]（1249 点）；来源 augment:independent-multistart。
- 分段：9 段（不连续成因 Ne_change×8），最大相邻角跃变 0.81°。主段 m∈[0.166, 0.957]，Ne=8，α∈[60.90°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.436] | 0.867 | 0.147 | 0.832 | 0.0529 |
| [0.468, 0.958] | 0.866 | 0.148 | 0.417 | 0.0448 |
| [0.980, 1.271] | 0.866 | 0.147 | 0.102 | 0.0440 |

结论：m 由 0.020 增至 1.271 时，圆度由 0.867 基本不变至 0.866，纹波由 0.147 变为 0.147。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt5.2.csv（数据文件 L2Chm15Alt78.csv）

![L2Chm15Alt78 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt78.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.125, 1.221]（1097 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.22°。主段 m∈[0.454, 1.097]，Ne=8，α∈[1.05°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.125, 0.454] | 0.937 | 0.065 | 0.732 | 0.0784 |
| [0.462, 0.911] | 0.947 | 0.055 | 0.446 | 0.0499 |
| [0.939, 1.221] | 0.956 | 0.045 | 0.096 | 0.0161 |

结论：m 由 0.125 增至 1.221 时，圆度由 0.937 升高至 0.956，纹波由 0.065 变为 0.045。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt8.6.csv（数据文件 L2Chm15Alt79.csv）

![L2Chm15Alt79 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt79.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.037, 1.179]（1143 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.03°。主段 m∈[0.574, 1.121]，Ne=8，α∈[2.99°, 88.65°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.037, 0.388] | 0.908 | 0.097 | 0.826 | 0.0850 |
| [0.417, 0.827] | 0.936 | 0.066 | 0.456 | 0.0518 |
| [0.856, 1.179] | 0.944 | 0.058 | 0.089 | 0.0201 |

结论：m 由 0.037 增至 1.179 时，圆度由 0.908 升高至 0.944，纹波由 0.097 变为 0.058。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt15.3.csv（数据文件 L2Chm15Alt80.csv）

![L2Chm15Alt80 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt80.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.779, 0.809]（31 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.88°。主段 m∈[0.779, 0.799]，Ne=8，α∈[8.37°, 88.92°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.779, 0.789] | 0.859 | 0.151 | 0.000 | 0.0722 |
| [0.790, 0.799] | 0.833 | 0.180 | 0.000 | 0.0702 |
| [0.800, 0.809] | 0.794 | 0.228 | 0.000 | 0.0685 |

结论：m 由 0.779 增至 0.809 时，圆度由 0.859 降低至 0.794，纹波由 0.151 变为 0.228。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt6.7.csv（数据文件 L2Chm15Alt81.csv）

![L2Chm15Alt81 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt81.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.041, 1.181]（1141 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.03°。主段 m∈[0.512, 1.111]，Ne=8，α∈[6.25°, 88.48°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.041, 0.421] | 0.887 | 0.122 | 0.809 | 0.0824 |
| [0.450, 0.801] | 0.907 | 0.099 | 0.503 | 0.0530 |
| [0.830, 1.181] | 0.941 | 0.061 | 0.145 | 0.0207 |

结论：m 由 0.041 增至 1.181 时，圆度由 0.887 升高至 0.941，纹波由 0.122 变为 0.061。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt15.4.csv（数据文件 L2Chm15Alt82.csv）

![L2Chm15Alt82 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt82.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.779, 1.176]（398 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.07°。主段 m∈[0.779, 1.063]，Ne=8，α∈[7.26°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.779, 0.911] | 0.876 | 0.131 | 0.000 | 0.0609 |
| [0.921, 1.053] | 0.896 | 0.110 | 0.000 | 0.0383 |
| [1.063, 1.176] | 0.923 | 0.080 | 0.000 | 0.0233 |

结论：m 由 0.779 增至 1.176 时，圆度由 0.876 升高至 0.923，纹波由 0.131 变为 0.080。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt14.7.csv（数据文件 L2Chm15Alt83.csv）

![L2Chm15Alt83 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt83.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.130]（1111 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.02°。主段 m∈[0.341, 1.046]，Ne=8，α∈[2.60°, 88.86°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.333] | 0.902 | 0.104 | 0.864 | 0.0634 |
| [0.340, 0.760] | 0.923 | 0.081 | 0.515 | 0.0457 |
| [0.788, 1.130] | 0.928 | 0.075 | 0.157 | 0.0240 |

结论：m 由 0.020 增至 1.130 时，圆度由 0.902 升高至 0.928，纹波由 0.104 变为 0.075。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt15.5.csv（数据文件 L2Chm15Alt84.csv）

![L2Chm15Alt84 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt84.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.770, 1.161]（392 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.16°。主段 m∈[0.772, 1.024]，Ne=8，α∈[11.65°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.770, 0.900] | 0.894 | 0.113 | 0.210 | 0.0400 |
| [0.910, 1.030] | 0.912 | 0.093 | 0.117 | 0.0290 |
| [1.040, 1.161] | 0.927 | 0.076 | 0.045 | 0.0212 |

结论：m 由 0.770 增至 1.161 时，圆度由 0.894 升高至 0.927，纹波由 0.113 变为 0.076。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt7.4.csv（数据文件 L2Chm15Alt85.csv）

![L2Chm15Alt85 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt85.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=2｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[1.094, 1.188]（95 点）；来源 augment:independent-multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.29°。主段 m∈[1.094, 1.188]，Ne=7，α∈[4.68°, 89.96°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.094, 1.125] | 0.933 | 0.069 | 0.000 | 0.0236 |
| [1.127, 1.156] | 0.953 | 0.048 | 0.000 | 0.0170 |
| [1.159, 1.188] | 0.955 | 0.046 | 0.000 | 0.0125 |

结论：m 由 1.094 增至 1.188 时，圆度由 0.933 升高至 0.955，纹波由 0.069 变为 0.046。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt13.7.csv（数据文件 L2Chm15Alt86.csv）

![L2Chm15Alt86 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt86.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.130]（1111 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.10°。主段 m∈[0.031, 1.001]，Ne=8，α∈[1.32°, 65.22°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.304] | 0.485 | 0.716 | 0.721 | 0.2326 |
| [0.333, 0.788] | 0.748 | 0.286 | 0.199 | 0.0979 |
| [0.816, 1.130] | 0.874 | 0.134 | 0.058 | 0.0415 |

结论：m 由 0.020 增至 1.130 时，圆度由 0.485 升高至 0.874，纹波由 0.716 变为 0.134。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt9.4.csv（数据文件 L2Chm15Alt87.csv）

![L2Chm15Alt87 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt87.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.236]（217 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.10°。主段 m∈[0.081, 0.163]，Ne=6，α∈[0.50°, 58.95°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.081] | 0.716 | 0.358 | 0.937 | 0.1422 |
| [0.086, 0.163] | 0.752 | 0.297 | 0.857 | 0.1328 |
| [0.164, 0.236] | 0.814 | 0.208 | 0.786 | 0.1233 |

结论：m 由 0.020 增至 0.236 时，圆度由 0.716 升高至 0.814，纹波由 0.358 变为 0.208。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt11.6.csv（数据文件 L2Chm15Alt88.csv）

![L2Chm15Alt88 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt88.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.702]（683 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.06°。主段 m∈[0.130, 0.702]，Ne=8，α∈[14.13°, 58.95°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.177] | 0.735 | 0.306 | 0.873 | 0.0910 |
| [0.194, 0.439] | 0.811 | 0.208 | 0.655 | 0.0753 |
| [0.457, 0.702] | 0.859 | 0.150 | 0.443 | 0.0575 |

结论：m 由 0.020 增至 0.702 时，圆度由 0.735 升高至 0.859，纹波由 0.306 变为 0.150。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt17.3.csv（数据文件 L2Chm15Alt89.csv）

![L2Chm15Alt89 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt89.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.920]（901 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.03°。主段 m∈[0.185, 0.920]，Ne=8，α∈[1.00°, 82.85°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.250] | 0.885 | 0.127 | 0.883 | 0.0609 |
| [0.273, 0.596] | 0.915 | 0.088 | 0.638 | 0.0482 |
| [0.620, 0.920] | 0.917 | 0.087 | 0.354 | 0.0342 |

结论：m 由 0.020 增至 0.920 时，圆度由 0.885 升高至 0.917，纹波由 0.127 变为 0.087。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt21.1.csv（数据文件 L2Chm15Alt90.csv）

![L2Chm15Alt90 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt90.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.157]（1138 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.06°。主段 m∈[0.220, 0.989]，Ne=8，α∈[9.83°, 88.90°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.369] | 0.864 | 0.143 | 0.837 | 0.0566 |
| [0.399, 0.865] | 0.885 | 0.121 | 0.485 | 0.0403 |
| [0.894, 1.157] | 0.901 | 0.104 | 0.171 | 0.0275 |

结论：m 由 0.020 增至 1.157 时，圆度由 0.864 升高至 0.901，纹波由 0.143 变为 0.104。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt20.1.csv（数据文件 L2Chm15Alt91.csv）

![L2Chm15Alt91 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt91.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.056]（1037 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.02°。主段 m∈[0.197, 0.910]，Ne=8，α∈[2.11°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.205] | 0.817 | 0.204 | 0.875 | 0.0735 |
| [0.232, 0.657] | 0.848 | 0.165 | 0.569 | 0.0520 |
| [0.684, 1.056] | 0.893 | 0.113 | 0.259 | 0.0320 |

结论：m 由 0.020 增至 1.056 时，圆度由 0.817 升高至 0.893，纹波由 0.204 变为 0.113。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt19.2.csv（数据文件 L2Chm15Alt92.csv）

![L2Chm15Alt92 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt92.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.984]（965 点）；来源 augment:independent-multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.05°。主段 m∈[0.020, 0.984]，Ne=8，α∈[8.82°, 83.91°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.341] | 0.887 | 0.120 | 0.852 | 0.0527 |
| [0.366, 0.662] | 0.898 | 0.107 | 0.574 | 0.0391 |
| [0.687, 0.984] | 0.904 | 0.100 | 0.299 | 0.0286 |

结论：m 由 0.020 增至 0.984 时，圆度由 0.887 升高至 0.904，纹波由 0.120 变为 0.100。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt12.4.csv（数据文件 L2Chm15Alt93.csv）

![L2Chm15Alt93 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt93.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.172]（1153 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.03°。主段 m∈[0.324, 1.109]，Ne=8，α∈[1.00°, 88.22°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.323] | 0.922 | 0.083 | 0.853 | 0.0651 |
| [0.324, 0.758] | 0.939 | 0.063 | 0.561 | 0.0443 |
| [0.788, 1.172] | 0.947 | 0.055 | 0.187 | 0.0200 |

结论：m 由 0.020 增至 1.172 时，圆度由 0.922 升高至 0.947，纹波由 0.083 变为 0.055。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt11.7.csv（数据文件 L2Chm15Alt94.csv）

![L2Chm15Alt94 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt94.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.113]（1094 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.06°。主段 m∈[0.174, 1.054]，Ne=8，α∈[10.14°, 58.96°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.328] | 0.838 | 0.171 | 0.862 | 0.0753 |
| [0.356, 0.776] | 0.867 | 0.139 | 0.528 | 0.0555 |
| [0.804, 1.113] | 0.898 | 0.107 | 0.176 | 0.0336 |

结论：m 由 0.020 增至 1.113 时，圆度由 0.838 升高至 0.898，纹波由 0.171 变为 0.107。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt13.8.csv（数据文件 L2Chm15Alt95.csv）

![L2Chm15Alt95 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt95.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.145]（1126 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.04°。主段 m∈[0.073, 1.030]，Ne=8，α∈[1.01°, 62.94°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.250] | 0.791 | 0.238 | 0.866 | 0.1324 |
| [0.279, 0.741] | 0.877 | 0.131 | 0.458 | 0.0723 |
| [0.770, 1.145] | 0.910 | 0.094 | 0.158 | 0.0302 |

结论：m 由 0.020 增至 1.145 时，圆度由 0.791 升高至 0.910，纹波由 0.238 变为 0.094。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt9.5.csv（数据文件 L2Chm15Alt96.csv）

![L2Chm15Alt96 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt96.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.176]（1157 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.02°。主段 m∈[0.348, 1.112]，Ne=8，α∈[5.49°, 57.14°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.316] | 0.844 | 0.166 | 0.865 | 0.0903 |
| [0.346, 0.761] | 0.880 | 0.125 | 0.507 | 0.0614 |
| [0.790, 1.176] | 0.924 | 0.079 | 0.102 | 0.0268 |

结论：m 由 0.020 增至 1.176 时，圆度由 0.844 升高至 0.924，纹波由 0.166 变为 0.079。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt17.4.csv（数据文件 L2Chm15Alt97.csv）

![L2Chm15Alt97 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt97.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.128, 1.205]（1078 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.07°。主段 m∈[0.182, 0.679]，Ne=7，α∈[1.11°, 88.99°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.128, 0.431] | 0.914 | 0.090 | 0.792 | 0.0682 |
| [0.459, 0.846] | 0.920 | 0.084 | 0.432 | 0.0443 |
| [0.873, 1.205] | 0.925 | 0.079 | 0.100 | 0.0228 |

结论：m 由 0.128 增至 1.205 时，圆度由 0.914 升高至 0.925，纹波由 0.090 变为 0.079。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt12.5.csv（数据文件 L2Chm15Alt98.csv）

![L2Chm15Alt98 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt98.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.157]（1138 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.02°。主段 m∈[0.527, 1.078]，Ne=8，α∈[4.96°, 87.07°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.340] | 0.882 | 0.124 | 0.848 | 0.0658 |
| [0.369, 0.748] | 0.905 | 0.099 | 0.508 | 0.0447 |
| [0.778, 1.157] | 0.931 | 0.071 | 0.139 | 0.0223 |

结论：m 由 0.020 增至 1.157 时，圆度由 0.882 升高至 0.931，纹波由 0.124 变为 0.071。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt12.6.csv（数据文件 L2Chm15Alt99.csv）

![L2Chm15Alt99 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt99.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.158]（1139 点）；来源 augment:independent-multistart。
- 分段：8 段（不连续成因 Ne_change×7），最大相邻角跃变 0.09°。主段 m∈[0.123, 1.053]，Ne=8，α∈[1.06°, 88.75°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.165] | 0.837 | 0.183 | 0.880 | 0.1337 |
| [0.195, 0.691] | 0.914 | 0.091 | 0.515 | 0.0782 |
| [0.720, 1.158] | 0.937 | 0.065 | 0.164 | 0.0271 |

结论：m 由 0.020 增至 1.158 时，圆度由 0.837 升高至 0.937，纹波由 0.183 变为 0.065。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt11.8.csv（数据文件 L2Chm15Alt100.csv）

![L2Chm15Alt100 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt100.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.170]（1151 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.04°。主段 m∈[0.108, 1.074]，Ne=8，α∈[7.21°, 59.31°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.314] | 0.867 | 0.140 | 0.880 | 0.0677 |
| [0.344, 0.786] | 0.901 | 0.103 | 0.532 | 0.0449 |
| [0.816, 1.170] | 0.924 | 0.079 | 0.172 | 0.0238 |

结论：m 由 0.020 增至 1.170 时，圆度由 0.867 升高至 0.924，纹波由 0.140 变为 0.079。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt17.5.csv（数据文件 L2Chm15Alt101.csv）

![L2Chm15Alt101 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt101.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 0.996]（977 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.04°。主段 m∈[0.082, 0.947]，Ne=8，α∈[1.01°, 79.80°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.245] | 0.822 | 0.198 | 0.866 | 0.0886 |
| [0.270, 0.645] | 0.855 | 0.155 | 0.535 | 0.0587 |
| [0.670, 0.996] | 0.891 | 0.116 | 0.234 | 0.0348 |

结论：m 由 0.020 增至 0.996 时，圆度由 0.822 升高至 0.891，纹波由 0.198 变为 0.116。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt13.9.csv（数据文件 L2Chm15Alt102.csv）

![L2Chm15Alt102 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt102.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.316, 1.200]（885 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.05°。主段 m∈[0.316, 1.135]，Ne=8，α∈[1.52°, 77.29°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.316, 0.633] | 0.882 | 0.128 | 0.536 | 0.0612 |
| [0.656, 0.973] | 0.906 | 0.099 | 0.231 | 0.0363 |
| [0.996, 1.200] | 0.931 | 0.071 | 0.049 | 0.0195 |

结论：m 由 0.316 增至 1.200 时，圆度由 0.882 升高至 0.931，纹波由 0.128 变为 0.071。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt22.1.csv（数据文件 L2Chm15Alt103.csv）

![L2Chm15Alt103 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt103.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.142]（1123 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.02°。主段 m∈[0.280, 1.033]，Ne=8，α∈[8.80°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.336] | 0.891 | 0.116 | 0.849 | 0.0453 |
| [0.365, 0.768] | 0.898 | 0.107 | 0.542 | 0.0335 |
| [0.796, 1.142] | 0.904 | 0.101 | 0.212 | 0.0253 |

结论：m 由 0.020 增至 1.142 时，圆度由 0.891 升高至 0.904，纹波由 0.116 变为 0.101。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt13.10.csv（数据文件 L2Chm15Alt104.csv）

![L2Chm15Alt104 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt104.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.185]（1166 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.06°。主段 m∈[0.242, 1.115]，Ne=8，α∈[1.00°, 73.73°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.348] | 0.902 | 0.102 | 0.851 | 0.0656 |
| [0.378, 0.826] | 0.921 | 0.082 | 0.503 | 0.0424 |
| [0.856, 1.185] | 0.930 | 0.072 | 0.135 | 0.0212 |

结论：m 由 0.020 增至 1.185 时，圆度由 0.902 升高至 0.930，纹波由 0.102 变为 0.072。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt12.7.csv（数据文件 L2Chm15Alt105.csv）

![L2Chm15Alt105 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt105.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.169]（1150 点）；来源 augment:independent-multistart。
- 分段：5 段（不连续成因 Ne_change×4），最大相邻角跃变 0.03°。主段 m∈[0.300, 1.079]，Ne=8，α∈[5.66°, 88.32°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.300] | 0.885 | 0.119 | 0.845 | 0.0649 |
| [0.314, 0.756] | 0.912 | 0.091 | 0.561 | 0.0448 |
| [0.786, 1.169] | 0.939 | 0.063 | 0.193 | 0.0206 |

结论：m 由 0.020 增至 1.169 时，圆度由 0.885 升高至 0.939，纹波由 0.119 变为 0.063。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt9.6.csv（数据文件 L2Chm15Alt106.csv）

![L2Chm15Alt106 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt106.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.170]（1151 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.04°。主段 m∈[0.241, 1.135]，Ne=8，α∈[1.00°, 57.89°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.255] | 0.917 | 0.088 | 0.892 | 0.0904 |
| [0.285, 0.757] | 0.937 | 0.066 | 0.570 | 0.0592 |
| [0.786, 1.170] | 0.945 | 0.057 | 0.172 | 0.0236 |

结论：m 由 0.020 增至 1.170 时，圆度由 0.917 升高至 0.945，纹波由 0.088 变为 0.057。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt9.7.csv（数据文件 L2Chm15Alt107.csv）

![L2Chm15Alt107 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt107.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.257, 1.175]（919 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.03°。主段 m∈[0.257, 1.112]，Ne=8，α∈[2.34°, 57.27°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.257, 0.563] | 0.762 | 0.270 | 0.460 | 0.0899 |
| [0.586, 0.892] | 0.848 | 0.167 | 0.118 | 0.0580 |
| [0.916, 1.175] | 0.912 | 0.092 | 0.000 | 0.0280 |

结论：m 由 0.257 增至 1.175 时，圆度由 0.762 升高至 0.912，纹波由 0.270 变为 0.092。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt13.11.csv（数据文件 L2Chm15Alt108.csv）

![L2Chm15Alt108 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt108.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.316, 1.179]（864 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.05°。主段 m∈[0.316, 1.127]，Ne=8，α∈[1.51°, 77.30°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.316, 0.603] | 0.914 | 0.090 | 0.590 | 0.0620 |
| [0.625, 0.913] | 0.934 | 0.069 | 0.353 | 0.0376 |
| [0.935, 1.179] | 0.941 | 0.061 | 0.114 | 0.0183 |

结论：m 由 0.316 增至 1.179 时，圆度由 0.914 升高至 0.941，纹波由 0.090 变为 0.061。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt13.12.csv（数据文件 L2Chm15Alt109.csv）

![L2Chm15Alt109 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt109.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.397, 1.176]（780 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.05°。主段 m∈[0.397, 1.095]，Ne=8，α∈[4.37°, 63.41°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.397, 0.656] | 0.838 | 0.180 | 0.265 | 0.1058 |
| [0.676, 0.936] | 0.864 | 0.147 | 0.070 | 0.0592 |
| [0.956, 1.176] | 0.914 | 0.090 | 0.000 | 0.0275 |

结论：m 由 0.397 增至 1.176 时，圆度由 0.838 升高至 0.914，纹波由 0.180 变为 0.090。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt9.8.csv（数据文件 L2Chm15Alt110.csv）

![L2Chm15Alt110 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt110.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.397, 1.176]（780 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.03°。主段 m∈[0.397, 1.097]，Ne=8，α∈[4.29°, 63.38°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.397, 0.656] | 0.870 | 0.139 | 0.312 | 0.1055 |
| [0.676, 0.936] | 0.913 | 0.090 | 0.176 | 0.0570 |
| [0.956, 1.176] | 0.935 | 0.067 | 0.070 | 0.0235 |

结论：m 由 0.397 增至 1.176 时，圆度由 0.870 升高至 0.935，纹波由 0.139 变为 0.067。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt13.13.csv（数据文件 L2Chm15Alt111.csv）

![L2Chm15Alt111 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt111.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.427, 1.182]（756 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.04°。主段 m∈[0.427, 0.815]，Ne=7，α∈[2.43°, 77.27°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.427, 0.698] | 0.921 | 0.082 | 0.523 | 0.0586 |
| [0.717, 0.949] | 0.933 | 0.070 | 0.271 | 0.0382 |
| [0.969, 1.182] | 0.939 | 0.062 | 0.052 | 0.0195 |

结论：m 由 0.427 增至 1.182 时，圆度由 0.921 升高至 0.939，纹波由 0.082 变为 0.062。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt12.8.csv（数据文件 L2Chm15Alt112.csv）

![L2Chm15Alt112 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt112.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.173]（1154 点）；来源 augment:independent-multistart。
- 分段：6 段（不连续成因 Ne_change×5），最大相邻角跃变 0.01°。主段 m∈[0.290, 1.102]，Ne=8，α∈[1.09°, 88.41°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.290] | 0.918 | 0.086 | 0.852 | 0.0644 |
| [0.315, 0.759] | 0.941 | 0.061 | 0.558 | 0.0427 |
| [0.788, 1.173] | 0.945 | 0.056 | 0.183 | 0.0185 |

结论：m 由 0.020 增至 1.173 时，圆度由 0.918 升高至 0.945，纹波由 0.086 变为 0.056。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt11.9.csv（数据文件 L2Chm15Alt113.csv）

![L2Chm15Alt113 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt113.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.434, 1.184]（751 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.04°。主段 m∈[0.434, 1.111]，Ne=8，α∈[5.99°, 56.62°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.434, 0.684] | 0.877 | 0.129 | 0.506 | 0.0581 |
| [0.703, 0.953] | 0.913 | 0.089 | 0.301 | 0.0380 |
| [0.972, 1.184] | 0.941 | 0.060 | 0.101 | 0.0196 |

结论：m 由 0.434 增至 1.184 时，圆度由 0.877 升高至 0.941，纹波由 0.129 变为 0.060。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt11.10.csv（数据文件 L2Chm15Alt114.csv）

![L2Chm15Alt114 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt114.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.434, 1.188]（755 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.06°。主段 m∈[0.434, 1.112]，Ne=8，α∈[7.20°, 56.62°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.434, 0.704] | 0.857 | 0.153 | 0.455 | 0.0575 |
| [0.724, 0.994] | 0.890 | 0.116 | 0.188 | 0.0376 |
| [1.014, 1.188] | 0.930 | 0.073 | 0.035 | 0.0211 |

结论：m 由 0.434 增至 1.188 时，圆度由 0.857 升高至 0.930，纹波由 0.153 变为 0.073。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt10.1.csv（数据文件 L2Chm15Alt115.csv）

![L2Chm15Alt115 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt115.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.041, 1.161]（1121 点）；来源 augment:independent-multistart。
- 分段：7 段（不连续成因 Ne_change×6），最大相邻角跃变 0.02°。主段 m∈[0.514, 1.098]，Ne=8，α∈[2.13°, 87.29°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.041, 0.299] | 0.909 | 0.097 | 0.867 | 0.0734 |
| [0.328, 0.730] | 0.935 | 0.067 | 0.543 | 0.0518 |
| [0.758, 1.161] | 0.943 | 0.059 | 0.161 | 0.0240 |

结论：m 由 0.041 增至 1.161 时，圆度由 0.909 升高至 0.943，纹波由 0.097 变为 0.059。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt19.3.csv（数据文件 L2Chm15Alt116.csv）

![L2Chm15Alt116 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt116.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.608, 1.181]（574 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.05°。主段 m∈[0.608, 0.905]，Ne=7，α∈[9.85°, 86.54°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.608, 0.828] | 0.893 | 0.113 | 0.406 | 0.0385 |
| [0.843, 1.019] | 0.907 | 0.098 | 0.199 | 0.0290 |
| [1.034, 1.181] | 0.926 | 0.077 | 0.039 | 0.0211 |

结论：m 由 0.608 增至 1.181 时，圆度由 0.893 升高至 0.926，纹波由 0.113 变为 0.077。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt20.2.csv（数据文件 L2Chm15Alt117.csv）

![L2Chm15Alt117 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt117.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.020, 1.227]（1208 点）；来源 augment:independent-multistart。
- 分段：9 段（不连续成因 Ne_change×8），最大相邻角跃变 0.20°。主段 m∈[0.280, 1.111]，Ne=8，α∈[1.74°, 89.00°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.020, 0.329] | 0.906 | 0.099 | 0.858 | 0.0561 |
| [0.360, 0.917] | 0.914 | 0.091 | 0.488 | 0.0388 |
| [0.948, 1.227] | 0.908 | 0.097 | 0.101 | 0.0251 |

结论：m 由 0.020 增至 1.227 时，圆度由 0.906 基本不变至 0.908，纹波由 0.099 变为 0.097。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt12.9.csv（数据文件 L2Chm15Alt118.csv）

![L2Chm15Alt118 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt118.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.580, 1.146]（567 点）；来源 augment:independent-multistart。
- 分段：3 段（不连续成因 Ne_change×2），最大相邻角跃变 0.03°。主段 m∈[0.580, 0.865]，Ne=7，α∈[6.15°, 85.24°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.580, 0.783] | 0.848 | 0.162 | 0.335 | 0.0564 |
| [0.797, 0.971] | 0.882 | 0.125 | 0.176 | 0.0390 |
| [0.986, 1.146] | 0.913 | 0.091 | 0.045 | 0.0258 |

结论：m 由 0.580 增至 1.146 时，圆度由 0.848 升高至 0.913，纹波由 0.162 变为 0.091。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt9.9.csv（数据文件 L2Chm15Alt119.csv）

![L2Chm15Alt119 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt119.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.257, 1.205]（949 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.05°。主段 m∈[0.257, 1.107]，Ne=8，α∈[2.20°, 57.27°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.257, 0.597] | 0.778 | 0.251 | 0.497 | 0.0878 |
| [0.621, 0.961] | 0.887 | 0.122 | 0.231 | 0.0506 |
| [0.986, 1.205] | 0.932 | 0.070 | 0.057 | 0.0211 |

结论：m 由 0.257 增至 1.205 时，圆度由 0.778 升高至 0.932，纹波由 0.251 变为 0.070。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt13.14.csv（数据文件 L2Chm15Alt120.csv）

![L2Chm15Alt120 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt120.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.788, 0.995]（208 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.18°。主段 m∈[0.885, 0.995]，Ne=7，α∈[9.98°, 70.23°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.788, 0.857] | 0.825 | 0.192 | 0.000 | 0.0659 |
| [0.862, 0.920] | 0.840 | 0.175 | 0.000 | 0.0561 |
| [0.926, 0.995] | 0.861 | 0.150 | 0.000 | 0.0470 |

结论：m 由 0.788 增至 0.995 时，圆度由 0.825 升高至 0.861，纹波由 0.192 变为 0.150。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt11.11.csv（数据文件 L2Chm15Alt121.csv）

![L2Chm15Alt121 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt121.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.700, 1.037]（338 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.15°。主段 m∈[0.700, 0.870]，Ne=8，α∈[12.40°, 55.26°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.700, 0.812] | 0.867 | 0.142 | 0.320 | 0.0466 |
| [0.820, 0.916] | 0.879 | 0.129 | 0.242 | 0.0401 |
| [0.924, 1.037] | 0.894 | 0.111 | 0.169 | 0.0339 |

结论：m 由 0.700 增至 1.037 时，圆度由 0.867 升高至 0.894，纹波由 0.142 变为 0.111。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt17.6.csv（数据文件 L2Chm15Alt122.csv）

![L2Chm15Alt122 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt122.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.904, 1.217]（314 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.15°。主段 m∈[0.904, 1.126]，Ne=8，α∈[6.03°, 82.34°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.904, 1.024] | 0.917 | 0.086 | 0.192 | 0.0261 |
| [1.032, 1.128] | 0.923 | 0.080 | 0.101 | 0.0211 |
| [1.131, 1.217] | 0.935 | 0.068 | 0.034 | 0.0180 |

结论：m 由 0.904 增至 1.217 时，圆度由 0.917 升高至 0.935，纹波由 0.086 变为 0.068。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt8.7.csv（数据文件 L2Chm15Alt123.csv）

![L2Chm15Alt123 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt123.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.029, 1.098]（1070 点）；来源 augment:independent-multistart。
- 分段：4 段（不连续成因 Ne_change×3），最大相邻角跃变 0.28°。主段 m∈[0.413, 1.098]，Ne=8，α∈[1.02°, 79.43°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.029, 0.357] | 0.913 | 0.090 | 0.842 | 0.0868 |
| [0.385, 0.686] | 0.932 | 0.070 | 0.573 | 0.0621 |
| [0.714, 1.098] | 0.947 | 0.055 | 0.244 | 0.0311 |

结论：m 由 0.029 增至 1.098 时，圆度由 0.913 升高至 0.947，纹波由 0.090 变为 0.055。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt11.12.csv（数据文件 L2Chm15Alt124.csv）

![L2Chm15Alt124 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt124.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.931, 1.122]（192 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.03°。主段 m∈[0.931, 1.049]，Ne=8，α∈[5.52°, 48.85°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.931, 0.994] | 0.916 | 0.087 | 0.150 | 0.0334 |
| [0.999, 1.053] | 0.921 | 0.082 | 0.108 | 0.0273 |
| [1.058, 1.122] | 0.930 | 0.073 | 0.089 | 0.0223 |

结论：m 由 0.931 增至 1.122 时，圆度由 0.916 升高至 0.930，纹波由 0.087 变为 0.073。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt13.15.csv（数据文件 L2Chm15Alt125.csv）

![L2Chm15Alt125 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt125.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[1.028, 1.145]（118 点）；来源 augment:independent-multistart。
- 分段：1 段（不连续成因 无），最大相邻角跃变 0.25°。主段 m∈[1.028, 1.145]，Ne=7，α∈[7.36°, 65.73°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.028, 1.067] | 0.888 | 0.119 | 0.000 | 0.0362 |
| [1.070, 1.106] | 0.900 | 0.105 | 0.000 | 0.0313 |
| [1.109, 1.145] | 0.913 | 0.090 | 0.000 | 0.0266 |

结论：m 由 1.028 增至 1.145 时，圆度由 0.888 升高至 0.913，纹波由 0.119 变为 0.090。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt13.16.csv（数据文件 L2Chm15Alt126.csv）

![L2Chm15Alt126 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt126.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[1.028, 1.143]（116 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 1.11°。主段 m∈[1.083, 1.143]，Ne=6，α∈[8.42°, 64.36°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.028, 1.066] | 0.885 | 0.122 | 0.000 | 0.0365 |
| [1.069, 1.101] | 0.892 | 0.114 | 0.000 | 0.0326 |
| [1.104, 1.143] | 0.902 | 0.103 | 0.001 | 0.0292 |

结论：m 由 1.028 增至 1.143 时，圆度由 0.885 升高至 0.902，纹波由 0.122 变为 0.103。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt3.1.csv（数据文件 L2Chm15Alt127.csv）

![L2Chm15Alt127 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt127.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[1.090, 1.203]（114 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.13°。主段 m∈[1.090, 1.168]，Ne=8，α∈[4.06°, 80.90°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.090, 1.127] | 0.953 | 0.048 | 0.074 | 0.0149 |
| [1.130, 1.168] | 0.954 | 0.047 | 0.048 | 0.0125 |
| [1.169, 1.203] | 0.956 | 0.045 | 0.019 | 0.0118 |

结论：m 由 1.090 增至 1.203 时，圆度由 0.953 基本不变至 0.956，纹波由 0.048 变为 0.045。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt1.1.csv（数据文件 L2Chm15Alt128.csv）

![L2Chm15Alt128 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt128.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[1.039, 1.206]（168 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.23°。主段 m∈[1.039, 1.179]，Ne=8，α∈[3.94°, 34.98°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [1.039, 1.094] | 0.934 | 0.068 | 0.039 | 0.0313 |
| [1.098, 1.154] | 0.941 | 0.060 | 0.002 | 0.0191 |
| [1.158, 1.206] | 0.957 | 0.044 | 0.000 | 0.0121 |

结论：m 由 1.039 增至 1.206 时，圆度由 0.934 升高至 0.957，纹波由 0.068 变为 0.044。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt4.2.csv（数据文件 L2Chm15Alt129.csv）

![L2Chm15Alt129 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt129.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.622, 1.206]（585 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.10°。主段 m∈[0.622, 1.161]，Ne=8，α∈[2.49°, 51.61°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.622, 0.816] | 0.930 | 0.073 | 0.346 | 0.0630 |
| [0.831, 1.026] | 0.935 | 0.067 | 0.161 | 0.0382 |
| [1.041, 1.206] | 0.944 | 0.058 | 0.008 | 0.0179 |

结论：m 由 0.622 增至 1.206 时，圆度由 0.930 升高至 0.944，纹波由 0.073 变为 0.058。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---

### L2Chm15Alt19.4.csv（数据文件 L2Chm15Alt130.csv）

![L2Chm15Alt130 开关角与磁链轨迹](https://raw.githubusercontent.com/1xrsssfds/SHEPWM-CHMPWM-solution-and-analysis/main/figs_all/L2Chm15Alt130.png)

- CHMPWM｜L2｜N=7｜K=15｜s₀=0｜表外解。
- 目标：CHM J_q，q=1.998，n≤801。
- 有解域 m∈[0.976, 1.160]（185 点）；来源 augment:independent-multistart。
- 分段：2 段（不连续成因 Ne_change×1），最大相邻角跃变 0.16°。主段 m∈[1.056, 1.160]，Ne=7，α∈[6.38°, 79.56°]。段内角度连续演化，跃变发生于段边界。

磁链轨迹随调制比的变化（roundness=rmin/rmax，理想圆为 1；六步极限约 0.866；ripple=(rmax−rmin)/r̄）：

| m 区间 | 圆度 | 纹波 | 零矢量占比 | WTHD |
|---|---:|---:|---:|---:|
| [0.976, 1.037] | 0.913 | 0.091 | 0.158 | 0.0243 |
| [1.042, 1.098] | 0.919 | 0.084 | 0.111 | 0.0222 |
| [1.103, 1.160] | 0.927 | 0.076 | 0.063 | 0.0200 |

结论：m 由 0.976 增至 1.160 时，圆度由 0.913 升高至 0.927，纹波由 0.091 变为 0.076。低 m 处圆度显著降低对应磁链轨迹退化为穿越原点的扁椭圆，属低调制比的几何形态。

---