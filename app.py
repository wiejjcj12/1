import streamlit as st
import pandas as pd
import os
from datetime import datetime
import streamlit.components.v1 as components

# 页面整体美化设置
st.set_page_config(page_title="青云志人生目标管家", layout="wide")

# ========== 广告位 顶部 ==========
ad_top = """
<div style="width:100%;height:130px;background:#f8f9fa;border-radius:8px;border:1px solid #eee;text-align:center;padding:15px;margin-bottom:20px;">
    <p style="font-size:16px;margin:0;color:#666;">📢 广告合作位</p>
    <p style="font-size:12px;color:#999;margin-top:8px;">此处可放入谷歌/头条/联盟广告代码</p>
</div>
"""
components.html(ad_top, height=140)

# 主标题
st.title("🎯 青云志人生目标管家")
st.divider()

# ========== 1. 基础信息区 ==========
st.subheader("📌 个人基础档案")
col1, col2, col3, col4 = st.columns(4)

with col1:
    name = st.text_input("👤 姓名")
    age = st.number_input("🎂 年龄", min_value=1, max_value=100, value=10)

with col2:
    zodiac = st.selectbox("🐉 生肖属相", ["鼠","牛","虎","兔","龙","蛇","马","羊","猴","鸡","狗","猪"])
    gender = st.selectbox("🚻 性别", ["男","女"])

with col3:
    stage = st.selectbox("📚 人生阶段", [
        "幼儿启蒙","小学阶段","初中阶段","高中阶段",
        "大学阶段","职场青年","中年提升","退休规划"
    ])

with col4:
    hobby_dir = st.selectbox("🌟 志向发展方向", [
        "学业精进","语言深造","艺术素养","音乐舞蹈",
        "体育运动","科技编程","创业经商","职场进阶"
    ])

# ========== 2. 志向目标详细设置 ==========
st.subheader("🎯 青云志向目标设定")
col_a, col_b = st.columns(2)

with col_a:
    goal_title = st.text_input("📝 目标志向名称", value="人生阶段性成长大志")
    level = st.selectbox("📊 目标难度层级", ["简单","一般","中等","较难","挑战级"])
    priority = st.selectbox("🔴 志向优先级", ["普通","一般","重要","非常重要"])

with col_b:
    time_cycle = st.selectbox("⏰ 志向达成周期", ["1个月","3个月","6个月","1年","2年","长期坚守"])
    progress = st.slider("📈 当前志向完成进度 %", 0, 100, 0)

# ========== 3. 志向规划详情 ==========
st.subheader("📖 青云规划详情")
need_desc = st.text_area("💡 自我愿景与成长期许")
way_desc = st.text_area("🛠️ 践行路径与实现方法")
resource_desc = st.text_area("📦 所需资源与助力支持")
remark = st.text_area("📝 长远寄语与人生备注")

# ========== 4. 保存志向规划 ==========
st.divider()
if st.button("✅ 保存青云志向规划", type="primary"):
    now_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    new_data = {
        "姓名": [name],
        "年龄": [age],
        "性别": [gender],
        "生肖属相": [zodiac],
        "人生阶段": [stage],
        "志向发展方向": [hobby_dir],
        "目标志向名称": [goal_title],
        "目标难度层级": [level],
        "志向优先级": [priority],
        "志向达成周期": [time_cycle],
        "当前进度%": [progress],
        "自我愿景期许": [need_desc],
        "践行实现路径": [way_desc],
        "所需资源支持": [resource_desc],
        "长远寄语备注": [remark],
        "记录创建时间": [now_time]
    }

    df_new = pd.DataFrame(new_data)
    file_name = "qingyunzhi_goal_data.csv"

    if os.path.exists(file_name):
        df_new.to_csv(file_name, mode="a", header=False, index=False, encoding="utf-8-sig")
    else:
        df_new.to_csv(file_name, index=False, encoding="utf-8-sig")

    st.success("🎉 青云志向已存档！心怀青云志，步步皆前程！")
    st.balloons()

# ========== 5. 志向档案记录 + 筛选功能 ==========
st.divider()
st.subheader("📋 我的青云志向档案")

if os.path.exists("qingyunzhi_goal_data.csv"):
    all_df = pd.read_csv("qingyunzhi_goal_data.csv", encoding="utf-8-sig")

    col_s1, col_s2 = st.columns(2)
    with col_s1:
        sel_stage = st.selectbox("按人生阶段筛选", ["全部"] + all_df["人生阶段"].unique().tolist())
    with col_s2:
        sel_prio = st.selectbox("按志向优先级筛选", ["全部"] + all_df["志向优先级"].unique().tolist())

    filter_df = all_df.copy()
    if sel_stage != "全部":
        filter_df = filter_df[filter_df["人生阶段"] == sel_stage]
    if sel_prio != "全部":
        filter_df = filter_df[filter_df["志向优先级"] == sel_prio]

    st.dataframe(filter_df, use_container_width=True)

    if st.button("🗑️ 清空所有志向档案（谨慎操作）"):
        os.remove("qingyunzhi_goal_data.csv")
        st.warning("已清空所有青云志向记录！")
else:
    st.info("暂无志向档案记录，填写个人志向即可保存存档～")

# ========== 广告位 底部 ==========
st.divider()
ad_bottom = """
<div style="width:100%;height:130px;background:#f8f9fa;border-radius:8px;border:1px solid #eee;text-align:center;padding:15px;margin-top:20px;">
    <p style="font-size:16px;margin:0;color:#666;">📢 广告合作位</p>
    <p style="font-size:12px;color:#999;margin-top:8px;">此处可放入谷歌/头条/联盟广告代码</p>
</div>
"""
components.html(ad_bottom, height=140)

st.caption("© 2026 青云志人生目标管家 | 免费工具，广告支持运营")
