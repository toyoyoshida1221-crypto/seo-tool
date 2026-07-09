import streamlit as st

st.title("SEO難易度可視化ツール")

# Webの世界を物理的な指標で体感する説明文
st.markdown("""
### Webの世界を物理的な指標で体感する
このツールは、特定の検索キーワードで表示されるWebページの膨大な情報を、物理的な「広さ」に置き換えて視覚化するものです。

**【考え方】**
* インターネット上に存在する1つのWebページを、**A4サイズの用紙1枚**として換算します。
* 現存するWebページを全てA4用紙に印刷すると、その総面積は**約6,200 km²**に達します。これは**三重県（約5,774 km²）よりも広い面積**です。
* この広大な探索範囲の中で、あなたのサイトがいかにして目立つかを戦略的に考えるための指標として活用してください。
""")

st.divider() # 区切り線

# 検索件数の入力
results = st.number_input("検索結果数を入力してください（約〇〇〇件の数字）", min_value=0)

if results > 0:
    # 面積計算
    area = results * 0.06237
    # m2をkm2に換算する計算を表示
    area_km2 = area / 1000000
    
    st.write(f"### 算出結果")
    st.write(f"**総面積:** {area:,.2f} m² （約 {area_km2:.4f} km²）")
    
    # 比較対象の判定
    if area < 6:
        place = "畳3枚分"
    elif area < 62:
        place = "小学校の教室1つ分"
    elif area < 310:
        place = "バスケットコート1面"
    elif area < 620:
        place = "テニスコート1面"
    elif area < 3100:
        place = "25mプール"
    elif area < 6200:
        place = "サッカーグラウンド1面"
    elif area < 31000:
        place = "野球場のフィールド"
    elif area < 62000:
        place = "東京ドームのグラウンド"
    elif area < 310000:
        place = "大規模遊園地"
    elif area < 620000:
        place = "巨大ショッピングモール"
    elif area < 3110000:
        place = "皇居外苑"
    else:
        place = "新宿区の1/3"
        
    st.success(f"この検索結果の広さは、おおよそ【 {place} 】に相当します！")
