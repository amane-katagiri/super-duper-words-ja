#!/usr/bin/env python3

import csv
import re
import sys

import ahocorasick

dakuon_pattern = re.compile(r"[がぎぐげござじずぜぞだぢづでどばびぶべぼぱぴぷぺぽゔ]")

def kana_to_hira(text):
    return "".join([
        chr(ord(c) - 96) if "ァ" <= c <= "ヶ" else
        c if c in ["ー"] else "" for c in text
    ])

def main():
    reader = csv.reader(sys.stdin)
    words = list()

    for row in reader:
        if len(row) < 13: continue

        pos1, pos2, pos3 = row[5], row[6], row[10]
        word = row[0]
        reading = row[11]

        is_common_noun = (pos1 == "名詞" and pos2 == "普通名詞")
        is_adj = (pos1 == "形容詞" and pos3 == "終止形-一般")

        hira_reading = kana_to_hira(reading)
        if (
            (is_common_noun or is_adj)
            and hira_reading != ""
            and 3 <= len(hira_reading) <= 6
            and not dakuon_pattern.search(hira_reading)
            and not hira_reading.startswith("を")
            and not hira_reading.startswith("ん")
            and not any("ァ" <= c <= "ヶ" for c in word)
            and not any(re.match(r'[ -~]+', word) for c in word)
        ):
            words.append(hira_reading)

    if not words:
        print("条件に合う単語が見つかりませんでした", file=sys.stderr)
        return

    # Aho-Corasick法による高速部分一致判定
    auto = ahocorasick.Automaton()
    for word in words:
        auto.add_word(word, word)
    auto.make_automaton()

    # 長い方を特定して排除する
    to_remove = set()
    for word in words:
        # wordの中に、自分以外の単語が含まれているかスキャン
        for end_index, found_word in auto.iter(word):
            if found_word != word:
                # 「東京都」の中に「東京」を見つけた場合、
                # 今見ている「東京都(word)」の方を削除リストに入れる
                to_remove.add(word)
                break # 一つでも含まれていればその単語は長い方なので確定

    # to_removeに入っていない単語だけを出力
    for word in sorted(set(words)):
        if word not in to_remove:
            print(word)

if __name__ == "__main__":
    main()
