#(C) 2022 - 2026 Takosumi
#This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
#If a copy of the MPL was not distributed with this file, You can obtain one at https://mozilla.org/MPL/2.0/.

import numpy as np
import copy
import unvocs_base

def prepare_spectrum(spec_mat):
    # スペクトルを平均したものを末尾に追加して出力する
    #入力：
    #    [2d numpy array] spec_mat: スペクトル
    #戻り値：
    #    [2d numpy array] spec_mat_new: 入力の末尾に全体の平均を追加したもの
    spec_mat_new = copy.copy(spec_mat)
    spec_mat_new = np.append(spec_mat_new, np.average(spec_mat_new, axis=0).reshape(1, -1), axis=0)
    return spec_mat_new

def estimate_division_pos(sa, si, su, se, so):
    # 変換に使用する分割位置を推定する
    #入力：
    #    [1d numpy array] sa, si, su, se, so: 母音あ・い・う・え・おのスペクトルを平均したもの
    #戻り値：
    #    [1d numpy array] result: 分割位置を記録した配列
    s1 = sa / np.average(sa)
    s2 = si / np.average(si)
    s3 = su / np.average(su)
    s4 = se / np.average(se)
    s5 = so / np.average(so)
    lim = len(s1)-2
    j = 1
    while (s3[j-1] > s3[j] or s3[j] <= s3[j+1] or s3[j] < s3[0]) and j < lim:
        j += 1
    d2 = j
    j = 1
    while (s2[j-1] > s2[j] or s2[j] <= s2[j+1] or s2[j] < s2[0]) and j < lim:
        j += 1
    while s2[j] > s1[j] and j < lim:
        j += 1
    d3 = j
    while (s1[j-1] > s1[j] or s1[j] <= s1[j+1]) and j < lim:
        j += 1
    d1 = j
    while (s3[j-1] <= s3[j] or s3[j] > s3[j+1]) and j < lim:
        j += 1
    d17 = j
    j = d3
    while (s5[j] < s2[j] or s5[j+1] >= s2[j+1]) and j < lim:
        j += 1
    while (s5[j-1] > s5[j] or s5[j] <= s5[j+1]) and j > 0:
        j -= 1
    d5 = j
    d4 = np.argmax(s1[:d3])
    j = min(d17, lim)
    while (s2[j-1] > s2[j] or s2[j] <= s2[j+1] or s2[j] < s1[j]) and j < lim:
        j += 1
    d6 = j
    j = min(d17, lim)
    while (s4[j-1] > s4[j] or s4[j] <= s4[j+1] or s4[j] < s1[j]) and j < lim:
        j += 1
    d5 = j
    if d6 < d5:
        j = d6
        while (s4[j-1] > s4[j] or s4[j] <= s4[j+1]) and j > 0:
            j -= 1
        d5 = j
    else:
        j = d5
        while (s2[j-1] > s2[j] or s2[j] <= s2[j+1]) and j < lim:
            j += 1
        d6 = j
    d7 = d3 + np.argmin(s4[d3:d5])
    d8 = d3 + np.argmin(s2[d3:d6])
    d5 = d7 + np.argmax(s4[d7:d5])
    if d17 < d5:
        d18 = d17 + np.argmax(s3[d17:d5])
    else:
        d18 = d17
    d17 = d3 + np.argmin(s3[d3:d18])
    j = min(2*d6 - d8, lim)
    while (s4[j-1] <= s4[j] or s4[j] > s4[j+1]) and j < lim:
        j += 1
    d9 = j
    j = min(2*d6 - d8, lim)
    while (s2[j-1] <= s2[j] or s2[j] > s2[j+1]) and j < lim:
        j += 1
    d10 = j
    j = min(d5, d6) + np.argmin(s1[min(d5, d6):max(d5, d6)])
    if s1[j-1] >= s1[j] and s1[j] >= s1[j+1]:
        while s1[j] >= s1[j+1] and j < lim:
            j += 1
    elif s1[j-1] <= s1[j] and s1[j] <= s1[j+1]:
        while s1[j-1] <= s1[j] and j > 0:
            j -= 1
    d11 = j
    j = d10
    while (s1[j-1] <= s1[j] or s1[j] > s1[j+1]) and j > 0:
        j -= 1
    d12 = j
    j = d10
    while (s1[j-1] <= s1[j] or s1[j] > s1[j+1]) and j < lim:
        j += 1
    if j-d10 < d10-d12:
        d12 = j
    j = d5
    if s3[j-1] >= s3[j] and s3[j] >= s3[j+1]:
        while s3[j] >= s3[j+1] and j < lim:
            j += 1
    elif s3[j-1] <= s3[j] and s3[j] <= s3[j+1]:
        while s3[j-1] <= s3[j] and j > 0:
            j -= 1
    d13 = j
    j = d9
    while (s3[j-1] <= s3[j] or s3[j] > s3[j+1]) and j > 0:
        j -= 1
    d14 = j
    j = d9
    while (s3[j-1] <= s3[j] or s3[j] > s3[j+1]) and j < lim:
        j += 1
    if j - d9 < d9 - d14:
        d14 = j
    j = min(d4, d5) + np.argmin(s5[min(d4, d5):max(d4, d5)])
    if s5[j-1] >= s5[j] and s5[j] >= s5[j+1]:
        while s5[j] >= s5[j+1] and j < lim:
            j += 1
    elif s5[j-1] <= s5[j] and s5[j] <= s5[j+1]:
        while s5[j-1] <= s5[j] and j > 0:
            j -= 1
    d15 = j
    j = d10
    while (s5[j-1] <= s5[j] or s5[j] > s5[j+1]) and j > 0:
        j -= 1
    d16 = j
    j = d10
    while (s5[j-1] <= s5[j] or s5[j] > s5[j+1]) and j < lim:
        j += 1
    if j - d10 < d10 - d16:
        d16 = j
    result = np.array([d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,d15,d16,d17,d18])
    return result

def split_and_convert(sp, ap, sa_old, si_old, su_old, se_old, so_old, sa_new, si_new, su_new, se_new, so_new, cut, cut1):
    # c++で記述した変換処理を呼び出してスペクトルを変換する
    # 入力：
    #    [2d numpy array] sp: 変換したい音声のスペクトル
    #    [2d numpy array] ap: 変換したい音声のaperiodicity
    #    [2d numpy array] sa_old, si_old, su_old, se_old, so_old: 変換元の話者の母音(あいうえお)のスペクトル
    #    [2d numpy array] sa_new, si_new, su_new, se_new, so_new: 変換先の話者の母音(あいうえお)のスペクトル
    #    [1d numpy array] cut: 変換元の話者の母音のスペクトルの分割位置
    #    [1d numpy array] cut1: 変換先の話者の母音のスペクトルの分割位置
    # 戻り値：なし(spを上書き)
    unvocs_base.split_and_convert(sp, ap, sa_old, si_old, su_old, se_old, so_old, sa_new, si_new, su_new, se_new, so_new, cut, cut1, 1e-10, 10, 0.3)

def convert_vowel_string_to_num(t):
    # load_lab関数で使用
    if (t == "a") or (t == "A"):
        return 0
    elif (t == "i") or (t == "I") or (t == "y"):
        return 1
    elif (t == "u") or (t == "U"):
        return 2
    elif (t == "e") or (t == "E"):
        return 3
    elif (t == "o") or (t == "O"):
        return 4
    elif (t == "sil") or (t == "pau"):
        return 5
    else:
        return 6

def load_lab(filename, length):
    # .labファイルを読み取ってnumpy arrayにセットする
    # Windows(UTF-16)とLinux(UTF-8)でパスの文字コードが違うなど色々面倒なのでpython側で処理
    #引数：
    #    [string] filename: .labファイルのパス
    #    [int] length: 対応する音声のスペクトルの時系列方向の長さ
    #戻り値：
    #    [1d numpy array] f, v_list, is_consonant: unvocs_base#separateの出力と同様

    with open(filename, "r", encoding="utf-8") as f:
        left_index1 = []
        right_index1 = []
        type_list = []
        for l in f:
            # BOMがあるなら除去 (VoiceVoxの吐くlabファイルはBOM付きのようなので一応の対応)
            # (当方としては、本ソフトに読ませるlabファイルはBOMなしUTF-8で保存することを推奨します。)
            if l[:1] == "\ufeff":
                l = l[1:]
            content = l.split()
            #時刻と音素種のデータを読み取る
            if len(content) >= 3:
                left_index1.append(float(content[0])/1e7)
                right_index1.append(float(content[1])/1e7)
                type_list.append(content[2])
    left_index = []
    right_index = []
    f = []
    v_list = []
    is_consonant = []
    for j in range(len(right_index1)):
        left_index.append(int(length*left_index1[j]/right_index1[-1]))
        right_index.append(int(length*right_index1[j]/right_index1[-1]))
    f.append(0)
    for j in range(len(right_index)):
        if (left_index[j] != f[-1]):
            f.append(left_index[j])
            v_list.append(5)
            is_consonant.append(0)
        if (right_index[j] != f[-1]):
            f.append(right_index[j])
            l = convert_vowel_string_to_num(type_list[j])
            if (l <= 5):
                v_list.append(l)
                is_consonant.append(0)
            #「ん」の場合は直前と同じ種類とみなす
            elif (type_list[j] == "N"):
                if (j != 0):
                    v_list.append(v_list[j-1])
                    is_consonant.append(0)
                # もし「ん」で始まっているなら「あ」とみなす
                else:
                    v_list.append(0)
                    is_consonant.append(0)
            # それ以外の子音の場合は前後に探索して最初に見つかった母音と同じ種類とみなす
            else:
                m = 0
                n = 0
                while (((j+m)<(len(v_list)-1)) and ((j-m)>0)):
                    m += 1
                    if (convert_vowel_string_to_num(type_list[j+m]) <= 4):
                        v_list.append(v_list[j+m])
                        n = 1
                    else:
                        if (convert_vowel_string_to_num(type_list[j-m]) <= 4):
                            v_list.append(v_list[j-m])
                            n = 1
                # 見つからなかったら「あ」とみなす
                if (n == 0):
                    v_list.append(0)
                is_consonant.append(1)
    # 右端がlengthでないなら間を無音とみなす
    if (f[-1] != length):
        f.append(length)
        v_list.append(5)
        is_consonant.append(0)
    f = np.array(f)
    v_list = np.array(v_list)
    is_consonant = np.array(is_consonant)
    print(f)
    print(v_list)
    return f, v_list, is_consonant

def load_lab_and_convert(sp, sa_new, si_new, su_new, se_new, so_new, cut, cut1, f, v_list, is_consonant):
    # c++で記述した変換処理を実行する
    # 引数：
    #    [2d numpy array] sp: 変換したい音声のスペクトル
    #    [2d numpy array] sa_old, si_old, su_old, se_old, so_old: 変換元の話者の母音(あいうえお)のスペクトル
    #    [2d numpy array] sa_new, si_new, su_new, se_new, so_new: 変換先の話者の母音(あいうえお)のスペクトル
    #    [1d numpy array] f, v_list, is_consonant: load_lab の戻り値
    # 戻り値：なし(spを上書き)
    unvocs_base.load_lab_and_convert(sp, sa_new, si_new, su_new, se_new, so_new, cut, cut1, f, v_list, is_consonant)
