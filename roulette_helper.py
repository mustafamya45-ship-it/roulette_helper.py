
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Roulette Helper")

st.title("Roulette Helper")
st.write("Enter last roulette numbers (comma-separated). The app summarizes simple trends.\n"
         "Disclaimer: This tool is for entertainment; roulette outcomes are random.")

def parse_numbers(s: str):
    out = []
    for x in s.split(","):
        x = x.strip()
        if x == "":
            continue
        if not x.lstrip("-").isdigit():
            continue
        n = int(x)
        if 0 <= n <= 36:
            out.append(n)
    return out

with st.form("input"):
    default_input = "26, 16, 9, 28, 35, 25, 19, 32, 20, 6"
    s = st.text_area("Last numbers (min 5, ideally 10-20):", default_input, height=80)
    ok = st.form_submit_button("Analyze")

if ok:
    nums = parse_numbers(s)
    if len(nums) < 5:
        st.warning("Please enter at least 5 valid numbers (0-36).")
    else:
        reds = {1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36}
        blacks = {2,4,6,8,10,11,13,15,17,20,22,24,26,28,29,31,33,35}

        colors = ["Red" if n in reds else "Black" if n in blacks else "Green" for n in nums]
        odd_even = ["Odd" if n % 2 == 1 else ("Even" if n != 0 else "0") for n in nums]
        ranges = ["1-18" if 1 <= n <= 18 else ("19-36" if 19 <= n <= 36 else "0") for n in nums]

        import pandas as pd
        df = pd.DataFrame({"Number": nums, "Color": colors, "Odd/Even": odd_even, "Range": ranges})
        st.subheader("Analysis Table")
        st.table(df)

        color_counts = pd.Series(colors).value_counts()
        oe_counts = pd.Series(odd_even).value_counts()
        range_counts = pd.Series(ranges).value_counts()

        top_color = color_counts.idxmax()
        top_oe = oe_counts.idxmax()
        top_range = range_counts.idxmax()

        hot_numbers = pd.Series(nums).value_counts().nlargest(3).index.tolist()

        st.subheader("Summary & Suggestion")
        st.write(f"Color trend: {top_color} ({int(color_counts[top_color])}/{len(nums)})")
        st.write(f"Odd/Even: {top_oe} ({int(oe_counts[top_oe])}/{len(nums)})")
        st.write(f"Range: {top_range} ({int(range_counts[top_range])}/{len(nums)})")
        st.write(f"Hot numbers: {hot_numbers}")
        st.success(f"Try: {top_range} + {top_oe}; hot -> {hot_numbers}")
