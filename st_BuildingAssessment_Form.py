import streamlit as st
import pandas as pd
import os
from decimal import ROUND_UP, Decimal, ROUND_HALF_UP
import math
import streamlit.components.v1 as components

# 初始化 session_state 中的 DataFrame（只執行一次）
if 'df' not in st.session_state:
    if os.path.isfile("default_data_CSV.csv"):
        st.session_state.df = pd.read_csv("default_data_CSV.csv")
        st.session_state.df.fillna('', inplace=True)
    else:
        columns = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
        empty_data = {col: ['' for _ in range(59)] for col in columns}
        st.sesion_state.df = pd.DataFrame(empty_data).astype('object')

# 初始化 session_state 中的 click_update_data (更新 switch)
if 'click_update_data' not in st.session_state:
    st.session_state.click_update_data = 0

# 初始化 session_state 中的 click_upload_button  (上傳按鈕)
if 'click_upload_button' not in st.session_state:
    st.session_state.click_upload_button = 0

# 初始化 session_state 中的 selectbox_data_constyp
if 'selectbox_data_constype' not in st.session_state:
    st.session_state.selectbox_data_constype = "自建"

# 初始化 session_state 中的 original_volume
if 'original_volume' not in st.session_state:
    st.session_state.original_volume = "原容獎勵(原容<法容)"

# 初始化 session_state 中的 original_volume_r
if 'original_volume_r' not in st.session_state:
    st.session_state.original_volume_r = 0.0

# 初始化 session_state 中的 file_upload_refleshed， 觀察上傳資料更新 df 是否完成
if 'file_upload_refleshed' not in st.session_state:
    st.session_state.file_upload_refleshed = True


# 頁面配置
st.set_page_config(layout="wide")

# 會計用四捨五入法 (Python 遇到 .5 會向偶數方向進或退位)
def round_decimal(value, digits=0, rounding=ROUND_HALF_UP):
    """
    精確地四捨五入數值，避免浮點誤差。
    
    參數:
        value: 可為 float、int 或 str
        digits: 要保留的小數位數
        rounding: 捨入方式（預設為 ROUND_HALF_UP）
    
    回傳:
        Decimal 型別的捨入結果，PS：回傳字串
    """
    # 轉成 Decimal 型別（建議用 str 轉換以避免 float 誤差）
    dec_value = Decimal(str(value))
    
    # 建立捨入格式，例如 digits=2 → Decimal("0.01")
    quantize_format = Decimal("1." + "0" * digits) if digits > 0 else Decimal("1")
    
    # 執行捨入
    return dec_value.quantize(quantize_format, rounding=rounding)

# 更新 input 值同時改變 click_update_data 在 session_state 中的值
def escape_upload_switch():
    st.session_state.click_update_data = 1

# 更新欄位的值，由 file_uploaler 觸發
def update_input_keys(df_av):
    st.session_state.projectname = df_av.at[0, "B"]
    st.session_state.projectdate = df_av.at[0, "H"]
    st.session_state.ownername = df_av.at[1, "C"]
    st.session_state.site = df_av.at[2, "C"]
    st.session_state.selectbox_data_constype = df_av.at[3, "C"]
    st.session_state.sitearea = float(df_av.at[4, "C"])
    st.session_state.use_sitearea = float(df_av.at[5, "C"])
    st.session_state.use_zone = df_av.at[6, "C"]
    st.session_state.house_coverage = float(df_av.at[7, "B"][8:-2])
    st.session_state.house_volume = float(df_av.at[8, "B"][8:-2])
    st.session_state.house_coverage_d = float(df_av.at[7, "C"])
    st.session_state.house_volume_d = float(df_av.at[8, "C"])
    st.session_state.arcade_area = float(df_av.at[28, "C"])
    st.session_state.checkbox_data_house_area = df_av.at[56, "E"].lower() == "true"
    st.session_state.house_area = float(df_av.at[10, "C"])
    st.session_state.original_volume = df_av.at[12, "B"]
    st.session_state.original_volume_r = float(df_av.at[12, "G"][:-1])/100
    st.session_state.structure_award = df_av.at[13, "B"]
    st.session_state.building_setback = df_av.at[14, "B"]
    st.session_state.resilaw_structure = df_av.at[15, "B"]
    st.session_state.green_building = df_av.at[16, "B"]
    st.session_state.intelligent_building = df_av.at[17, "B"]
    st.session_state.accessible_building = df_av.at[18, "B"]
    st.session_state.public_facility = df_av.at[19, "B"]
    st.session_state.schedule_award = df_av.at[20, "B"]
    st.session_state.sitesize_award = df_av.at[21, "B"]
    st.session_state.ground_parkingarea = float(df_av.at[24, "C"])
    st.session_state.stairlobby_method = df_av.at[56, "B"]    
    st.session_state.adding_parking_award = float(df_av.at[42, "C"])
    st.session_state.checkbox_parking_B_area = df_av.at[56, "F"].lower() == "true"
    st.session_state.name_parking_B = df_av.at[42, "E"][:-7]
    st.session_state.parking_B_area = float(df_av.at[42, "G"])
    st.session_state.parking_A_std = float(df_av.at[43, "C"])
    st.session_state.parking_B_std = float(df_av.at[44, "C"])
    st.session_state.parking_MA_std = float(df_av.at[43, "G"])
    st.session_state.parking_MB_std = float(df_av.at[44, "G"])
    st.session_state.use_tech_regulation = df_av.at[56, "G"].lower() == "true"
    st.session_state.parking_exemption = float(df_av.at[44, "A"])
    st.session_state.parking_auto_calculation = df_av.at[56, "H"].lower() == "true"
    st.session_state.parking_car_regulated = float(df_av.at[45, "C"])
    st.session_state.parking_motor_regulated = float(df_av.at[45, "G"])
    st.session_state.parking_car_self = float(df_av.at[46, "C"])
    st.session_state.parking_car_surf_award = float(df_av.at[47, "C"])
    st.session_state.parking_car_mach_award = float(df_av.at[48, "C"])
    st.session_state.motor_award = float(df_av.at[46, "G"])
    st.session_state.parking_truck = float(df_av.at[50, "C"])
    st.session_state.minor_public = float(df_av.at[31, "H"][:-1])
    st.session_state.undergroundarea_method = df_av.at[56, "C"].lower() == "true"
    st.session_state.undergroundarea = float(df_av.at[31, "C"])
    st.session_state.balconyarea_method = df_av.at[56, "D"]
    st.session_state.underground_method = df_av.at[57, "B"]
    st.session_state.underground_rate = float(df_av.at[34, "C"])/100
    st.session_state.ground_stairs = df_av.at[57, "C"]
    st.session_state.ck_underground_story = df_av.at[57, "D"].lower() == "true"
    st.session_state.ck_ground_story = df_av.at[57, "E"].lower() == "true"
    st.session_state.ground_story = float(df_av.at[34, "G"][2:3])
    st.session_state.underground_story = int(df_av.at[34, "F"][2:3])
    st.session_state.roof_story = int(df_av.at[57, "F"])
    st.session_state.ck_underground_public = df_av.at[57, "G"].lower() == "true"
    st.session_state.underground_public = float(df_av.at[36, "C"])
    st.session_state.ck_overhang_area = df_av.at[57, "H"].lower() == "true"
    st.session_state.overhang_area = float(df_av.at[38, "C"])
    st.session_state.overview_project = df_av.at[51, "B"]
    st.session_state.major_road = float(df_av.at[52, "H"][:-1])
    st.session_state.major_road_setback = float(df_av.at[53, "H"][:-1])
    st.session_state.sel_height_building = df_av.at[58, "B"]
    st.session_state.height_building = float(df_av.at[54, "H"][:-1])
    st.session_state.height_limits_1 = df_av.at[52, "B"]
    st.session_state.sel_height_limits_2 = df_av.at[53, "B"]
    if df_av.at[53, "E"] == "------":
        st.session_state.height_limits_2 = 0.0
    else:
        st.session_state.height_limits_2 = float(df_av.at[53, "E"])
    st.session_state.zone_mountains = df_av.at[6, "F"]
    st.session_state.zone_rivers = df_av.at[7, "F"]
    st.session_state.zone_militaries = df_av.at[8, "F"]
    st.session_state.zone_envirement = df_av.at[4, "H"]
    st.session_state.zone_floodctl = df_av.at[5, "H"]
    st.session_state.zone_airstation = df_av.at[6, "H"]
    st.session_state.zone_citydesign = df_av.at[7, "H"]
    st.session_state.zone_traffic = df_av.at[8, "H"]
    # st.session_state. = df_av.at[, ""]

# 定義 callback 函數， selectbox 沒有辦法傳入 uploaded_df 內的值，只能在程式載入時設一個 state 綁給 key，state 有綁 key 無法修改，只能讀取
def reset_selectbox():    
    st.session_state.selectbox_data_constype = "自建"
    st.session_state.original_volume = "原容獎勵(原容<法容)"
    st.session_state.file_upload_refleshed = False

# 採用簡單 df 名稱
df_av =  st.session_state.df

# upload csv file 後，更新欄位(keys)的值，一定要在 st.rerun() 後，否則系統不修改 key 的值
if st.session_state.click_upload_button == 1:
    update_input_keys(df_av) # 更新 input widgets 值
    st.session_state.click_upload_button = 0 # 上傳按鈕關閉

# 獎勵字典
dic_original_volume = {"原容獎勵(原容<法容)": 0.0, "原容獎勵(原容>法容，採實際原容)": 0.1, "原容獎勵(原容>法容，基準容積10%)": 0.1}
dic_structure_award = {"評估應限期補強或拆除": 0.1, "評估結構安全未達最低等級": 0.08, "30年結構安全未達一定標準且改善不具效益或無昇降機": 0.06}
dic_building_setback = {"無道路退縮獎勵": 0.0, "計畫道路退縮淨寬4公尺": 0.1, "計畫道路退縮淨寬2公尺": 0.08}
dic_resilaw_structure = {"法定建築物耐震設計": 0.0, "取得耐震設計標章": 0.1, "住宅性能評估結構安全一級": 0.06, "住宅性能評估結構安全二級": 0.04, "住宅性能評估結構安全三級": 0.02}
dic_green_building = {"法定綠建築指標": 0.0, "綠建築鑽石級": 0.1, "綠建築黃金級": 0.08, "綠建築銀級": 0.06, "綠建築銅級": 0.04, "綠建築合格級": 0.02}
dic_intelligent_building = {"無智慧建築證書": 0.0, "智慧建築鑽石級": 0.1, "智慧建築黃金級": 0.08, "智慧建築銀級": 0.06, "智慧建築銅級": 0.04, "智慧建築合格級": 0.02}
dic_accessible_building = {"法定無障礙環境設計": 0.0, "無障住宅標章": 0.05, "無障住宅性能一級": 0.04, "無障住宅性能二級":0.03}
dic_public_facility = {"無開闢周邊公共設施": 0.0, "有開闢周邊公共設施": 0.05}
dic_schedule_award = {"時程獎勵(109.5.9前)": 0.1, "時程獎勵(109.5.9起)": 0.08, "時程獎勵(110.5.9起)": 0.06, "時程獎勵(111.5.9起)": 0.04, "時程獎勵(112.5.9起)": 0.02, "時程獎勵(113.5.9起)": 0.01}
dic_sitesize_award = {
    "基地規模<200㎡": 0.0, "200㎡≦基地規模<300㎡": 0.02, "300㎡≦基地規模<400㎡": 0.025, "400㎡≦基地規模<500㎡": 0.03, "500㎡≦基地規模<600㎡": 0.035, "600㎡≦基地規模<700㎡": 0.04, 
    "700㎡≦基地規模<800㎡": 0.045, "800㎡≦基地規模<900㎡": 0.05, "900㎡≦基地規模<1000㎡": 0.055, "1000㎡≦基地規模<1100㎡": 0.06, "1100㎡≦基地規模<1200㎡": 0.065, "1200㎡≦基地規模<1300㎡": 0.07,
    "1300㎡≦基地規模<1400㎡": 0.075, "1400㎡≦基地規模<1500㎡": 0.08, "1500㎡≦基地規模<1600㎡": 0.085, "1600㎡≦基地規模<1700㎡": 0.09, "1700㎡≦基地規模<1800㎡": 0.095, "1800㎡≦基地規模": 0.1
}
# dic_ = {"": , "": , "": }
# dic_ = {"": , "": , "": }
# dic_ = {"": , "": , "": }
# dic_ = {"": , "": , "": }
# dic_ = {"": , "": , "": }

# 左側參數面板及資料更新
with st.sidebar:
    st.header("參數面板")
    # value 只有在第1次載入時會指定給input，所以需要 key 指令file_uploade後的指定，但還是會跟函式 update_input_keys 衝突
    data_projectname = st.text_input("開發案名：", key="projectname", placeholder="○○○開發計畫評估表", on_change=escape_upload_switch) # , value=df_av.at[0, "B"]
    data_projectdate = st.text_input("評估日期", key="projectdate", placeholder="114-7-29",  on_change=escape_upload_switch) # , value=df_av.at[0, "H"]
    data_ownername = st.text_input("業主：", key="ownername", placeholder="王小明 先生/小姐", on_change=escape_upload_switch) # , value=df_av.at[1, "C"]
    data_site = st.text_area("基地位置：", height=95, key="site", placeholder="○○市○○段○○小段11、22、33等三筆地號", on_change=escape_upload_switch) # , value=df_av.at[2, "C"]
    data_constype = st.sidebar.selectbox("開發方式：", ["自建", "協議合建", "權力變換"], key = "selectbox_data_constype", on_change=escape_upload_switch) # , index=0
    data_sitearea = st.sidebar.number_input("基地面積：", format="%0.2f", key="sitearea", placeholder=0.00, step=1.0, on_change=escape_upload_switch) # , value=float(df_av.at[4, "C"])
    data_use_sitearea = st.sidebar.number_input("使用基地面積：", format="%0.2f", key="use_sitearea", placeholder=0.00, step=1.0, on_change=escape_upload_switch) # , value=float(df_av.at[5, "C"])
    data_use_zone = st.sidebar.text_input("使用分區：", key="use_zone", placeholder="住宅區", on_change=escape_upload_switch) # , value=df_av.at[6, "C"]
    data_house_coverage = st.sidebar.number_input("法定建蔽率：", placeholder=0, key="house_coverage", step=1.0, on_change=escape_upload_switch) # , value=float(df_av.at[7, "B"][8:-2])
    data_house_volume = st.sidebar.number_input("法定容積率：", placeholder=0, key="house_volume", step=1.0, on_change=escape_upload_switch) # , value=float(df_av.at[8, "B"][8:-2])
    data_house_coverage_d = st.sidebar.number_input("規劃建蔽率：", placeholder=0, key="house_coverage_d", step=1.0, on_change=escape_upload_switch) # , value=float(df_av.at[7, "C"])
    data_house_volume_d = st.sidebar.number_input("規劃容積率：", placeholder=0, key="house_volume_d", step=1.0, on_change=escape_upload_switch) # , value=float(df_av.at[8, "C"])
    data_arcade_area = st.sidebar.number_input("騎樓面積：", placeholder=0, key="arcade_area", step=1.0, on_change=escape_upload_switch) # , value=float(df_av.at[28, "C"])
    show_data_house_area = st.checkbox("手動輸入'預估開發建築面積'(不勾選自動計算):", key="checkbox_data_house_area", on_change=escape_upload_switch)
    if show_data_house_area: # 手動輸入
        if "house_area" in st.session_state: # file_uploader 觸發 "house_area"
            value = st.session_state.get("house_area")  # number_input(初次渲染) 會渲染內定值 0，強制設定 value 初始值，不會 value 與 key 衝突 (網頁刷新時是uncheck，不會渲染)
            data_house_area = st.sidebar.number_input("預估開發建築面積：", placeholder=0.0, value=value, key="house_area", step=1.0, on_change=escape_upload_switch)
        else: # 自動計算
            data_house_area = st.sidebar.number_input("預估開發建築面積：", placeholder=0.0, value=float(df_av.at[10, "C"]), key="house_area", step=1.0, on_change=escape_upload_switch)
    else:
        data_house_area = round((data_sitearea-data_arcade_area)*data_house_coverage_d/100 + data_arcade_area, 2)
    select_original_volume = st.selectbox("原容積與法定容積狀況：", dic_original_volume.keys(), key = "original_volume", on_change=escape_upload_switch) # , index=0
    if select_original_volume == "原容獎勵(原容>法容，採實際原容)":
        data_original_volume_r = st.sidebar.number_input("原容高於法容之比例：", placeholder=0.00, key="original_volume_r", step=0.01, on_change=escape_upload_switch) # % 需剔除 , value=float(df_av.at[12, "G"][:-1])/100
    elif select_original_volume == "原容獎勵(原容>法容，基準容積10%)":
        data_original_volume_r = dic_original_volume["原容獎勵(原容>法容，基準容積10%)"]
    else:
        data_original_volume_r = 0.0
    select_structure_award = st.selectbox("結構安全評估獎勵：", dic_structure_award.keys(), key = "structure_award", on_change=escape_upload_switch) # , index=2
    select_building_setback = st.selectbox("建築物退縮獎勵：", dic_building_setback.keys(), key = "building_setback", on_change=escape_upload_switch) # , index=2
    select_resilaw_structure = st.selectbox("住宅法結構獎勵：", dic_resilaw_structure.keys(), key = "resilaw_structure", on_change=escape_upload_switch)
    select_green_building = st.selectbox("綠建築獎勵：", dic_green_building.keys(), key = "green_building", on_change=escape_upload_switch)
    select_intelligent_building = st.selectbox("智慧建築獎勵：", dic_intelligent_building.keys(), key = "intelligent_building", on_change=escape_upload_switch)
    select_accessible_building = st.selectbox("無障礙建築獎勵：", dic_accessible_building.keys(), key = "accessible_building", on_change=escape_upload_switch)
    select_public_facility = st.selectbox("開闢公共設施獎勵：", dic_public_facility.keys(), key = "public_facility", on_change=escape_upload_switch)
    select_schedule_award = st.selectbox("期程獎勵：", dic_schedule_award.keys(), key = "schedule_award", on_change=escape_upload_switch)
    select_sitesize_award = st.selectbox("基地規模獎勵：", dic_sitesize_award.keys(), key = "sitesize_award", on_change=escape_upload_switch)
    data_ground_parkingarea = st.sidebar.number_input("地上停車面積：", format="%0.2f", key="ground_parkingarea", placeholder=0.00, step=1.0, on_change=escape_upload_switch)
    select_ground_stairs = st.selectbox("地面層樓梯數量：", ["1座樓梯", "2座以上樓梯"], key = "ground_stairs", on_change=escape_upload_switch)
    select_stairlobby_method = st.selectbox("梯廳優待面積計算法：", ["0", "自動計算"], key = "stairlobby_method", on_change=escape_upload_switch)
    data_adding_parking_award = st.sidebar.number_input("增設停車獎勵(0.00%)：", placeholder=0.0, key="adding_parking_award", step=1.0, on_change=escape_upload_switch)
    show_parking_B_area = st.checkbox("有兩類(B)以上停車位計算標準", key="checkbox_parking_B_area", on_change=escape_upload_switch)
    if show_parking_B_area:
        data_name_parking_B = st.text_input("第二類停車位計算標準之使用類別：", key="name_parking_B", placeholder="零售業",  on_change=escape_upload_switch) + "(B)面積概估"
        data_parking_B_area = st.sidebar.number_input("第二類停車類別(B)總面積(㎡)：", placeholder=0.0, key="parking_B_area", step=1.0, on_change=escape_upload_switch)
        data_parking_A_std = st.sidebar.number_input("法定汽車位標準(A)(㎡)：", placeholder=0.0, key="parking_A_std", step=1.0, on_change=escape_upload_switch)
        data_parking_B_std = st.sidebar.number_input("法定汽車位標準(B)(㎡)：", placeholder=0.0, key="parking_B_std", step=1.0, on_change=escape_upload_switch)
        data_parking_MA_std = st.sidebar.number_input("法定機車位標準(A)(㎡)：", placeholder=0.0, key="parking_MA_std", step=1.0, on_change=escape_upload_switch)
        data_parking_MB_std = st.sidebar.number_input("法定機車位標準(B)(㎡)：", placeholder=0.0, key="parking_MB_std", step=1.0, on_change=escape_upload_switch)
    else:
        data_name_parking_B = "(B)面積概估"
        data_parking_B_area = 0.0
        data_parking_A_std = st.sidebar.number_input("法定汽車位標準(A)(㎡)：", placeholder=0.0, key="parking_A_std", step=1.0, on_change=escape_upload_switch)
        data_parking_B_std = 0.0
        data_parking_MA_std = st.sidebar.number_input("法定機車位標準(A)(㎡)：", placeholder=0.0, key="parking_MA_std", step=1.0, on_change=escape_upload_switch)
        data_parking_MB_std = 0.0
    check_use_tech_regulation = st.checkbox("依技術規則計算法定車位：", key="use_tech_regulation", on_change=escape_upload_switch)
    if check_use_tech_regulation:
        select_parking_exemption = st.selectbox("技術規則停車位免設標準：", [300, 500], key = "parking_exemption", on_change=escape_upload_switch)
    else:
        select_parking_exemption = 0.0
    check_parking_auto_calculation = st.checkbox("自動計算法定停車位：", key="parking_auto_calculation", on_change=escape_upload_switch)
    if not check_parking_auto_calculation:
        # file_uploader 觸發會啟動 session_state, 設定初始值 value 會衝突(和上面 house_area 不同，因為 uncheck (網頁刷新時同時渲染已有key值)，不能設 value 會與 key 衝突)
        if "parking_car_regulated" in st.session_state: 
            data_parking_car_regulated = st.sidebar.number_input("法定汽車位(平面+機械)(輛)：", placeholder=0, key="parking_car_regulated", step=1, on_change=escape_upload_switch)
        else: # 避免切換 checkbox 時, 無初始值會是 placeholder
            data_parking_car_regulated = st.sidebar.number_input("法定汽車位(平面+機械)(輛)：", placeholder=0, value=int(df_av.at[45, "C"]), key="parking_car_regulated", step=1, on_change=escape_upload_switch)
        if "parking_motor_regulated" in st.session_state:
            data_parking_motor_regulated = st.sidebar.number_input("法定機車位(輛)：", placeholder=0, key="parking_motor_regulated", step=1, on_change=escape_upload_switch)
        else:
            data_parking_motor_regulated = st.sidebar.number_input("法定機車位(輛)：", placeholder=0, value=int(df_av.at[45, "G"]), key="parking_motor_regulated", step=1, on_change=escape_upload_switch)
    else:
        pass # 於更新按鈕中引用其他數據自動計算
    data_parking_car_self = st.sidebar.number_input("自設汽車位(平面)數量(輛)：", placeholder=0.0, key="parking_car_self", step=1.0, on_change=escape_upload_switch)
    data_parking_car_surf_award = st.sidebar.number_input("獎勵汽車位(平面)數量(輛)：", placeholder=0.0, key="parking_car_surf_award", step=1.0, on_change=escape_upload_switch)
    data_parking_car_mach_award = st.sidebar.number_input("獎勵汽車位(機械)數量(輛)：", placeholder=0.0, key="parking_car_mach_award", step=1.0, on_change=escape_upload_switch)
    data_parking_motor_award = st.sidebar.number_input("獎勵機車位數量(輛)：", placeholder=0.0, key="motor_award", step=1.0, on_change=escape_upload_switch)
    data_parking_truck = st.sidebar.number_input("設置總裝卸位數量(輛)：", placeholder=0.0, key="parking_truck", step=1.0, on_change=escape_upload_switch)
    check_undergroundarea_method = st.checkbox("手動輸入地下層總面積(不勾選自動計算)：", key = "undergroundarea_method", on_change=escape_upload_switch)
    if check_undergroundarea_method : # 手動輸入地下層總面積
        if "undergroundarea" in st.session_state:
            value = st.session_state.get("undergroundarea")
            data_undergroundarea = st.sidebar.number_input("地下層總面積(㎡)：", placeholder=0.0, value=value, key="undergroundarea", step=1.0, on_change=escape_upload_switch)
        else:
            data_undergroundarea = st.sidebar.number_input("地下層總面積(㎡)：", placeholder=0.0, value=float(df_av.at[36,"C"]), key="undergroundarea", step=1.0, on_change=escape_upload_switch)
    else: # 自動計算
        pass # 於更新按鈕中引用其他數據自動計算
    check_ground_story = st.checkbox("手動輸入地上層樓層數(不勾選自動計算)：", key = "ck_ground_story", on_change=escape_upload_switch)
    if check_ground_story:
        if "ground_story" in st.session_state:
            value=st.session_state.get("ground_story")
            data_ground_story = st.sidebar.number_input("地上層樓層數(層)：", placeholder=0.0, value=value, key="ground_story", step=1.0, on_change=escape_upload_switch)
        else:
            data_ground_story = st.sidebar.number_input("地上層樓層數(層)：", placeholder=0.0, value=float(df_av.at[34, "G"][2:3]), key="ground_story", step=1.0, on_change=escape_upload_switch)
    else:
        pass # 於更新按鈕中引用其他數據自動計算
    select_balconyarea_method = st.selectbox("陽台允建面積計算法：", ["無共用梯廳", "有共用梯廳"], key = "balconyarea_method", on_change=escape_upload_switch)
    select_underground_method = st.selectbox("地下室開挖率計算法：", 
        ["自行輸入", "建蔽率1.1倍", "建蔽率1.2倍", "建蔽率1.3倍", "建蔽率1.4倍", "建蔽率1.5倍", "建蔽率1.6倍", "建蔽率1.7倍", "建蔽率1.8倍", "建蔽率1.9倍", "山坡地限制公式"]
        , key = "underground_method", on_change=escape_upload_switch
    )
    if select_underground_method == "自行輸入":
        data_underground_rate = st.sidebar.number_input("地下室開挖率(<1.0)：", placeholder=0, key="underground_rate", step=0.01, on_change=escape_upload_switch)
    check_underground_story = st.checkbox("手動輸入地下層樓層數(不勾選自動計算)：", key = "ck_underground_story", on_change=escape_upload_switch)
    if check_underground_story:
        if "underground_story" in st.session_state:
            value=st.session_state.get("underground_story")
            data_underground_story = st.sidebar.number_input("地下層樓層數(層)：", placeholder=0, value=value, key="underground_story", step=1, on_change=escape_upload_switch)
        else:
            data_underground_story = st.sidebar.number_input("地下層樓層數(層)：", placeholder=0, value=int(df_av.at[34, "F"][2:3]), key="underground_story", step=1, on_change=escape_upload_switch)
    else:
        pass # 於更新按鈕中引用其他數據自動計算
    select_roof_story = st.selectbox("屋頂突出物樓層數：", [0, 1, 2, 3], key="roof_story", on_change=escape_upload_switch)
    data_minor_public = st.sidebar.number_input("當層小公面積(建議40~80㎡)：", key="minor_public", step=1.0, on_change=escape_upload_switch)
    check_underground_public = st.checkbox("手動輸入地下層公設面積(不勾選自動計算)：", key = "ck_underground_public", on_change=escape_upload_switch)
    if check_underground_public:
        if "underground_public" in st.session_state:
            value=st.session_state.get("underground_public")
            data_underground_public = st.sidebar.number_input("地下層公設面積(㎡)：", placeholder=0.0, value=value, key="underground_public", step=1.0, on_change=escape_upload_switch)
        else:
            data_underground_public = st.sidebar.number_input("地下層公設面積(㎡)：", placeholder=0.0, value=float(df_av.at[36, "C"]), key="underground_public", step=1.0, on_change=escape_upload_switch)
    else:
        pass # 於更新按鈕中引用其他數據自動計算
    check_overhang_area = st.checkbox("手動輸入雨遮面積(不勾選自動計算)：", key = "ck_overhang_area", on_change=escape_upload_switch)
    if check_overhang_area:
        if "overhang_area" in st.session_state:
            value=st.session_state.get("overhang_area")
            data_overhang_area = st.sidebar.number_input("雨遮面積(㎡)：", placeholder=0.0, value=value, key="overhang_area", step=1.0, on_change=escape_upload_switch)
        else:
            data_overhang_area = st.sidebar.number_input("雨遮面積(㎡)：", placeholder=0.0, value=float(df_av.at[38, "C"]), key="overhang_area", step=1.0, on_change=escape_upload_switch)
    else:
        pass # 於更新按鈕中引用其他數據自動計算
    data_overview_project = st.text_area("建築概述：", height=120, key="overview_project", placeholder="○幢○棟；B○F~B○F停車兼防空避難；○F店舖；○F~○○F住宅。", on_change=escape_upload_switch)
    data_major_road = st.sidebar.number_input("面前道路寬度(m)：", placeholder=0.0, key="major_road", step=1.0, on_change=escape_upload_switch)
    data_major_road_setback = st.sidebar.number_input("建築物牆面退縮距離(m)：", placeholder=0.0, key="major_road_setback", step=1.0, on_change=escape_upload_switch)
    select_height_building = st.selectbox("建築物高度計算法：", ["自行輸入", "一層4.2m，樓上3.6m", "每層4.2m", "每層4.0m", "每層3.6m", "每層3.2m", "每層3.0m"], key="sel_height_building", on_change=escape_upload_switch)
    if select_height_building == "自行輸入":
        if "height_building" in st.session_state:
            value = st.session_state.get("height_building")
            data_height_building = st.sidebar.number_input("建築物設計高度(m)：", placeholder=0.0, value=value, key="height_building", step=1.0, on_change=escape_upload_switch)
        else:
            data_height_building = st.sidebar.number_input("建築物設計高度(m)：", placeholder=0.0, value=float(df_av.at[54, "H"][:-1]), key="height_building", step=1.0, on_change=escape_upload_switch)
    else:
        pass # 於更新按鈕中自動計算
    select_height_limits_1 = st.selectbox(
        "建築物高度限制法規(一)：", 
        [
        "建築技術規則容積管制高度限制約︰", "臺北市土管限制高度約(住)：", "臺北市土管限制高度約(商)：", 
        "臺北市綜合設計放寬高度：", "臺北市都市更新放寬高度：", "臺北市危老放寬高度約："
        ], 
        key="height_limits_1", 
        on_change=escape_upload_switch
    )
    select_height_limits_2 = st.selectbox(
        "建築物高度限制法規(二)：", 
        [
        "非山坡地、航空管制或其他高度管制範圍：", "山坡地建築物高度限制︰", "航空或其他管制禁限建高度："
        ], 
        key="sel_height_limits_2", 
        on_change=escape_upload_switch
    )
    if select_height_limits_2 == "航空或其他管制禁限建高度：":
        if "height_limits_2" in st.session_state:
            value = st.session_state.get("height_limits_2")
            if type(value) != float:
                value = 0.0
            data_height_limits_2 = st.sidebar.number_input("航空或其他高度限制(m)：", placeholder=0.0, value=value, key="height_limits_2", step=1.0, on_change=escape_upload_switch)
        else:
            if not float(df_av.at[53, "E"]): 
                value = 0.0 
            else:
                value = float(df_av.at[53, "E"])
            data_height_limits_2 = st.sidebar.number_input("航空或其他高度限制(m)：", placeholder=0.0, value=value, key="height_limits_2", step=1.0, on_change=escape_upload_switch)
    else:
        pass # 於更新按鈕中自動計算
    select_zone_mountains = st.selectbox("是否位於山坡地範圍：", ["待查", "是", "否"], key = "zone_mountains", on_change=escape_upload_switch)
    select_zone_rivers = st.selectbox("是否位於河川地範圍：", ["待查", "是", "否"], key = "zone_rivers", on_change=escape_upload_switch)
    select_zone_militaries = st.selectbox("是否位於軍事管制區範圍：", ["待查", "是", "否"], key = "zone_militaries", on_change=escape_upload_switch)
    select_zone_envirement = st.selectbox("是否達環評管制門檻：", ["待查", "是", "否"], key = "zone_envirement", on_change=escape_upload_switch)
    select_zone_floodctl = st.selectbox("是否達出流管制門檻：", ["待查", "是", "否"], key = "zone_floodctl", on_change=escape_upload_switch)
    select_zone_airstation = st.selectbox("是否位於航空管制區範圍：", ["待查", "是", "否"], key = "zone_airstation", on_change=escape_upload_switch)
    select_zone_citydesign = st.selectbox("是否達都審管制門檻：", ["待查", "是", "否"], key = "zone_citydesign", on_change=escape_upload_switch)
    select_zone_traffic = st.selectbox("是否達交評管制門檻：", ["待查", "是", "否"], key = "zone_traffic", on_change=escape_upload_switch)


    # 更新資料表按鈕
    if st.button("更新資料", on_click=escape_upload_switch):
        try :
            # 更新 df 資料
            if data_projectname !="": df_av.at[0, "B"] = data_projectname
            if data_projectdate !="": df_av.at[0, "H"] = data_projectdate
            if data_ownername !="": df_av.at[1, "C"] = data_ownername
            if data_site !="": df_av.at[2, "C"] = data_site
            if data_constype !="": df_av.at[3, "C"] = data_constype 
            if data_sitearea !=0: df_av.at[4, "C"] = str(data_sitearea) # 基地面積(m2), object 欄為不可以為數值
            if data_sitearea !=0: df_av.at[4, "E"] = str(round_decimal(data_sitearea * 0.3025, 2)) # 基地面積(坪)
            if data_use_sitearea !=0: df_av.at[5, "C"] = str(data_use_sitearea) # 使用基地面積(m2)
            if data_use_sitearea !=0: df_av.at[5, "E"] = str(round_decimal(data_use_sitearea * 0.3025, 2)) # 使用基地面積(坪)
            if data_use_zone !="": df_av.at[6, "C"] = data_use_zone
            if data_house_coverage !=0: df_av.at[7, "B"] = "規劃建蔽率(法定" + f"{data_house_coverage:.0f}" + "%)"
            if data_house_volume !=0: df_av.at[8, "B"] = "規劃容積率(法定" + f"{data_house_volume:.0f}" + "%)"
            if data_house_coverage_d !=0: df_av.at[7, "C"] = f"{data_house_coverage_d:.0f}"
            if data_house_volume_d !=0: df_av.at[8, "C"] = f"{data_house_volume_d:.0f}"
            df_av.at[28, "C"] = f"{data_arcade_area:.2f}" # 騎樓(m2)
            df_av.at[28, "E"] = f"{data_arcade_area*0.3025:.2f}" # 騎樓(坪)
            data_house_maxarea_a = round((data_use_sitearea-data_arcade_area)*data_house_coverage_d/100, 2) + data_arcade_area
            df_av.at[9, "C"] = f"{data_house_maxarea_a:.2f}" # 允建最大建築面積(m2)
            df_av.at[9, "E"] = f"{round_decimal(data_house_maxarea_a*0.3025, 2):.2f}" # 允建最大建築面積(坪)
            df_av.at[56, "E"] = str(show_data_house_area)
            if data_house_area !=0: df_av.at[10, "C"] = f"{data_house_area:.2f}" # 預估最大建築面積(m2)
            if data_house_area !=0: df_av.at[10, "E"] = f"{round_decimal(data_house_area*0.3025,2):.2f}" # 預估最大建築面積(坪)
            if show_data_house_area: 
                df_av.at[10, "G"] = "" #取消 (騎樓) 加註
            else:
                df_av.at[10, "G"] = "(含騎樓)" #加註 (騎樓)
            data_standard_volume = round(data_use_sitearea*data_house_volume/100, 2) # 基準容積(python calculation)
            df_av.at[11, "C"] = f"{data_standard_volume:.2f}" # 基準容積(m2)
            df_av.at[11, "E"] = f"{round_decimal(data_standard_volume*0.3025, 2):.2f}" # 基準容積(坪)
            if select_original_volume != "": df_av.at[12, "B"] = select_original_volume # 原容獎勵(名稱)
            data_original_volume = data_standard_volume*data_original_volume_r # 原容獎勵(面積)(python value)
            df_av.at[12, "C"] = f"{round_decimal(data_original_volume, 2):.2f}" # 原容獎勵(面積)(m2)
            df_av.at[12, "E"] = f"{round_decimal(data_original_volume*0.3025, 2):.2f}" # 原容獎勵(面積)(坪)
            df_av.at[12, "G"] = f"{data_original_volume_r:.2%}" # 原容獎勵(%)
            df_av.at[13, "B"] = select_structure_award # 結構評估獎勵(名稱)
            if select_structure_award =="評估應限期補強或拆除":
                data_structrue_award_r = dic_structure_award["評估應限期補強或拆除"]
            elif select_structure_award =="評估結構安全未達最低等級":
                data_structrue_award_r =  dic_structure_award["評估結構安全未達最低等級"]
            else:
                data_structrue_award_r = dic_structure_award["30年結構安全未達一定標準且改善不具效益或無昇降機"]
            data_structrue_award_v = data_standard_volume * data_structrue_award_r # 結構獎勵(面積)(python value)
            df_av.at[13, "C"] = f"{round_decimal(data_structrue_award_v, 2):.2f}" # 結構獎勵(面積)(m2)
            df_av.at[13, "E"] = f"{round_decimal(data_structrue_award_v*0.3025, 2):.2f}" # 結構獎勵(面積)(坪)
            df_av.at[13, "G"] = f"{data_structrue_award_r:.2%}" # 結構獎勵(%)
            df_av.at[14, "B"] = select_building_setback # 道路退縮獎勵(名稱)
            if select_building_setback =="計畫道路退縮淨寬4公尺":
                data_building_setback_r = dic_building_setback["計畫道路退縮淨寬4公尺"]
            elif select_building_setback =="計畫道路退縮淨寬2公尺":
                data_building_setback_r = dic_building_setback["計畫道路退縮淨寬2公尺"]
            else:
                data_building_setback_r = 0.0
            data_building_setback_v = data_standard_volume * data_building_setback_r # 退縮獎勵(面積)(python value)
            df_av.at[14, "C"] = f"{round_decimal(data_building_setback_v, 2):.2f}" # 退縮獎勵(面積)(m2)
            df_av.at[14, "E"] = f"{round_decimal(data_building_setback_v*0.3025, 2):.2f}" # 退縮獎勵(面積)(坪)
            df_av.at[14, "G"] = f"{data_building_setback_r:.2%}" # 退縮獎勵(%)
            df_av.at[15, "B"] = select_resilaw_structure # 住宅法結構獎勵(名稱)
            if select_resilaw_structure =="取得耐震設計標章":
                data_resilaw_structure_r = dic_resilaw_structure["取得耐震設計標章"]
            elif select_resilaw_structure =="住宅性能評估結構安全一級":
                data_resilaw_structure_r = dic_resilaw_structure["住宅性能評估結構安全一級"]
            elif select_resilaw_structure =="住宅性能評估結構安全二級":
                data_resilaw_structure_r = dic_resilaw_structure["住宅性能評估結構安全二級"]
            elif select_resilaw_structure =="住宅性能評估結構安全三級":
                data_resilaw_structure_r = dic_resilaw_structure["住宅性能評估結構安全三級"]
            else:
                data_resilaw_structure_r = 0.0
            data_resilaw_structure_v = data_standard_volume * data_resilaw_structure_r # 住宅法結構獎勵(面積)(python value)
            df_av.at[15, "C"] = f"{round_decimal(data_resilaw_structure_v, 2):.2f}" # 住宅法結構獎勵(面積)(m2)
            df_av.at[15, "E"] = f"{round_decimal(data_resilaw_structure_v*0.3025, 2):.2f}" # 住宅法結構獎勵(面積)(坪)
            df_av.at[15, "G"] = f"{data_resilaw_structure_r:.2%}" # 住宅法結構獎勵(%)
            df_av.at[16, "B"] = select_green_building # 綠建築獎勵(名稱)
            if select_green_building =="綠建築鑽石級":
                data_green_building_r = dic_green_building["綠建築鑽石級"]
            elif select_green_building =="綠建築黃金級":
                data_green_building_r = dic_green_building["綠建築黃金級"]
            elif select_green_building =="綠建築銀級":
                data_green_building_r = dic_green_building["綠建築銀級"]
            elif select_green_building =="綠建築銅級":
                data_green_building_r = dic_green_building["綠建築銅級"]
            elif select_green_building =="綠建築合格級":
                data_green_building_r = dic_green_building["綠建築合格級"]
            else:
                data_green_building_r = 0.0
            data_green_building_v = data_standard_volume * data_green_building_r # 綠建築獎勵(面積)(python value)
            df_av.at[16, "C"] = f"{round_decimal(data_green_building_v, 2):.2f}" # 綠建築獎勵(面積)(m2)
            df_av.at[16, "E"] = f"{round_decimal(data_green_building_v*0.3025, 2):.2f}" # 綠建築獎勵(面積)(坪)
            df_av.at[16, "G"] = f"{data_green_building_r:.2%}" # 綠建築獎勵(%)
            df_av.at[17, "B"] = select_intelligent_building # 智慧建築獎勵(名稱)
            if select_intelligent_building =="智慧建築鑽石級":
                data_intelligent_building_r = dic_intelligent_building["智慧建築鑽石級"]
            elif select_intelligent_building =="智慧建築黃金級":
                data_intelligent_building_r = dic_intelligent_building["智慧建築黃金級"]
            elif select_intelligent_building =="智慧建築銀級":
                data_intelligent_building_r = dic_intelligent_building["智慧建築銀級"]
            elif select_intelligent_building =="智慧建築銅級":
                data_intelligent_building_r = dic_intelligent_building["智慧建築銅級"]
            elif select_intelligent_building =="智慧建築合格級":
                data_intelligent_building_r = dic_intelligent_building["智慧建築合格級"]
            else:
                data_intelligent_building_r = 0.0
            data_intelligent_building_v = data_standard_volume * data_intelligent_building_r # 智慧建築獎勵(面積)(python value)
            df_av.at[17, "C"] = f"{round_decimal(data_intelligent_building_v, 2):.2f}" # 智慧建築獎勵(面積)(m2)
            df_av.at[17, "E"] = f"{round_decimal(data_intelligent_building_v*0.3025, 2):.2f}" # 智慧建築獎勵(面積)(坪)
            df_av.at[17, "G"] = f"{data_intelligent_building_r:.2%}" # 智慧建築獎勵(%)
            df_av.at[18, "B"] = select_accessible_building # 無障礙建築獎勵(名稱)
            if select_accessible_building =="無障住宅標章":
                data_accessible_building_r = dic_accessible_building["無障住宅標章"]
            elif select_accessible_building =="無障住宅性能一級":
                data_accessible_building_r = dic_accessible_building["無障住宅性能一級"]
            elif select_accessible_building =="無障住宅性能二級":
                data_accessible_building_r = dic_accessible_building["無障住宅性能二級"]
            else:
                data_accessible_building_r = 0.0
            data_accessible_building_v = data_standard_volume * data_accessible_building_r # 無障礙建築獎勵(面積)(python value)
            df_av.at[18, "C"] = f"{round_decimal(data_accessible_building_v, 2):.2f}" # 無障礙建築獎勵(面積)(m2)
            df_av.at[18, "E"] = f"{round_decimal(data_accessible_building_v*0.3025, 2):.2f}" # 無障礙建築獎勵(面積)(坪)
            df_av.at[18, "G"] = f"{data_accessible_building_r:.2%}" # 無障礙建築獎勵(%)
            df_av.at[19, "B"] = select_public_facility # 開闢公共設施獎勵(名稱)
            if select_public_facility =="有開闢周邊公共設施":
                data_public_facility_r = dic_public_facility["有開闢周邊公共設施"]
            else:
                data_public_facility_r = 0.0
            data_public_facility_v = data_standard_volume * data_public_facility_r # 開闢公共設施獎勵(面積)(python value)
            df_av.at[19, "C"] = f"{round_decimal(data_public_facility_v, 2):.2f}" # 開闢公共設施獎勵(面積)(m2)
            df_av.at[19, "E"] = f"{round_decimal(data_public_facility_v*0.3025, 2):.2f}" # 開闢公共設施獎勵(面積)(坪)
            df_av.at[19, "G"] = f"{data_public_facility_r:.2%}" # 開闢公共設施獎勵(%)
            dada_sumup_award_30 = (
                data_original_volume_r + data_structrue_award_r + data_building_setback_r + 
                data_resilaw_structure_r + data_green_building_r + data_intelligent_building_r 
                + data_accessible_building_r + data_public_facility_r
            ) # 30% 上限之獎勵項目總和(python value)
            df_av.at[19, "H"] = f"{round_decimal(dada_sumup_award_30, 4):.2%}≦30%" # 30% 上限之獎勵項目總和(會計計算格式)
            df_av.at[20, "B"] = select_schedule_award # 期程獎勵(名稱)
            if select_schedule_award =="時程獎勵(109.5.9前)":
                data_schedule_award_r = dic_schedule_award["時程獎勵(109.5.9前)"]
            elif select_schedule_award =="時程獎勵(109.5.9起)":
                data_schedule_award_r = dic_schedule_award["時程獎勵(109.5.9起)"]
            elif select_schedule_award =="時程獎勵(110.5.9起)":
                data_schedule_award_r = dic_schedule_award["時程獎勵(110.5.9起)"]
            elif select_schedule_award =="時程獎勵(111.5.9起)":
                data_schedule_award_r = dic_schedule_award["時程獎勵(111.5.9起)"]
            elif select_schedule_award =="時程獎勵(112.5.9起)":
                data_schedule_award_r = dic_schedule_award["時程獎勵(112.5.9起)"]
            else:
                data_schedule_award_r = 0.01
            data_schedule_award_v = data_standard_volume * data_schedule_award_r # 期程獎勵(面積)(python value)
            df_av.at[20, "C"] = f"{round_decimal(data_schedule_award_v, 2):.2f}" # 期程獎勵(面積)(m2)
            df_av.at[20, "E"] = f"{round_decimal(data_schedule_award_v*0.3025, 2):.2f}" # 期程獎勵(面積)(坪)
            df_av.at[20, "G"] = f"{data_schedule_award_r:.2%}" # 期程獎勵(%)
            df_av.at[21, "B"] = select_sitesize_award # 基地規模獎勵(名稱)
            if select_sitesize_award =="基地規模<200㎡":
                data_sitesize_award_r = dic_sitesize_award["基地規模<200㎡"]
            elif select_sitesize_award =="200㎡≦基地規模<300㎡":
                data_sitesize_award_r = dic_sitesize_award["200㎡≦基地規模<300㎡"]
            elif select_sitesize_award =="300㎡≦基地規模<400㎡":
                data_sitesize_award_r = dic_sitesize_award["300㎡≦基地規模<400㎡"]
            elif select_sitesize_award =="400㎡≦基地規模<500㎡":
                data_sitesize_award_r = dic_sitesize_award["400㎡≦基地規模<500㎡"]
            elif select_sitesize_award =="500㎡≦基地規模<600㎡":
                data_sitesize_award_r = dic_sitesize_award["500㎡≦基地規模<600㎡"]
            elif select_sitesize_award =="600㎡≦基地規模<700㎡":
                data_sitesize_award_r = dic_sitesize_award["600㎡≦基地規模<700㎡"]
            elif select_sitesize_award =="700㎡≦基地規模<800㎡":
                data_sitesize_award_r = dic_sitesize_award["700㎡≦基地規模<800㎡"]
            elif select_sitesize_award =="800㎡≦基地規模<900㎡":
                data_sitesize_award_r = dic_sitesize_award["800㎡≦基地規模<900㎡"]
            elif select_sitesize_award =="900㎡≦基地規模<1000㎡":
                data_sitesize_award_r = dic_sitesize_award["900㎡≦基地規模<1000㎡"]
            elif select_sitesize_award =="1000㎡≦基地規模<1100㎡":
                data_sitesize_award_r = dic_sitesize_award["1000㎡≦基地規模<1100㎡"]
            elif select_sitesize_award =="1100㎡≦基地規模<1200㎡":
                data_sitesize_award_r = dic_sitesize_award["1100㎡≦基地規模<1200㎡"]
            elif select_sitesize_award =="1200㎡≦基地規模<1300㎡":
                data_sitesize_award_r = dic_sitesize_award["1200㎡≦基地規模<1300㎡"]
            elif select_sitesize_award =="1300㎡≦基地規模<1400㎡":
                data_sitesize_award_r = dic_sitesize_award["1300㎡≦基地規模<1400㎡"]
            elif select_sitesize_award =="1400㎡≦基地規模<1500㎡":
                data_sitesize_award_r = dic_sitesize_award["1400㎡≦基地規模<1500㎡"]
            elif select_sitesize_award =="1500㎡≦基地規模<1600㎡":
                data_sitesize_award_r = dic_sitesize_award["1500㎡≦基地規模<1600㎡"]
            elif select_sitesize_award =="1600㎡≦基地規模<1700㎡":
                data_sitesize_award_r = dic_sitesize_award["1600㎡≦基地規模<1700㎡"]
            elif select_sitesize_award =="1700㎡≦基地規模<1800㎡":
                data_sitesize_award_r = dic_sitesize_award["1700㎡≦基地規模<1800㎡"]
            else:
                data_sitesize_award_r = 0.1
            data_sitesize_award_v = data_standard_volume * data_sitesize_award_r # 基地規模獎勵(面積)(python value)
            df_av.at[21, "C"] = f"{round_decimal(data_sitesize_award_v, 2):.2f}" # 基地規模獎勵(面積)(m2)
            df_av.at[21, "E"] = f"{round_decimal(data_sitesize_award_v*0.3025, 2):.2f}" # 基地規模獎勵(面積)(坪)
            df_av.at[21, "G"] = f"{data_sitesize_award_r:.2%}" # 基地規模獎勵(%)
            data_unused_volume = data_standard_volume - data_use_sitearea*data_house_volume_d*0.01 # 未使用容積(python value)
            df_av.at[22, "C"] = f"{round_decimal(data_unused_volume, 2):.2f}" # 未使用容積(面積)(m2)
            df_av.at[22, "E"] = f"{round_decimal(data_unused_volume*0.3025, 2):.2f}" # 未使用容積(面積)(坪)
            data_living_volume = (
                data_standard_volume +
                round(data_original_volume, 2) + 
                round(data_structrue_award_v, 2) + 
                round(data_building_setback_v, 2) +
                round(data_resilaw_structure_v, 2) + 
                round(data_green_building_v, 2) + 
                round(data_intelligent_building_v, 2) + 
                round(data_accessible_building_v, 2) + 
                round(data_public_facility_v, 2) + 
                round(data_schedule_award_v, 2) + 
                round(data_sitesize_award_v, 2) - 
                round(data_unused_volume, 2)
            ) # 興建容積(面積)(python value)
            df_av.at[23, "C"] = f"{round_decimal(data_living_volume, 2):.2f}" # 興建容積(面積)(m2)
            df_av.at[23, "E"] = f"{round_decimal(data_living_volume*0.3025, 2):.2f}" # 興建容積(面積)(坪)
            df_av.at[24, "C"] = f"{round_decimal(data_ground_parkingarea, 2):.2f}" # 地上停車(面積)(m2)
            df_av.at[24, "E"] = f"{round_decimal(data_ground_parkingarea*0.3025, 2):.2f}" # 地上停車(面積)(坪)
            df_av.at[56, "B"] = select_stairlobby_method # 梯廳優待面積計算法(隱藏行)
            df_av.at[56, "C"] = str(check_undergroundarea_method) # 地下層總面積計算法(隱藏行)
            df_av.at[56, "D"] = select_balconyarea_method # 陽台允建面積計算法(隱藏行)
            df_av.at[57, "B"] = select_underground_method # 地下室開挖率計算法(隱藏行)
            df_av.at[57, "C"] = select_ground_stairs # 地面層樓梯數量(隱藏行)
            df_av.at[57, "D"] = str(check_underground_story) # 地下層樓層數計算法(隱藏行)
            df_av.at[57, "E"] = str(check_ground_story) # 地面層樓層數計算法(隱藏行)
            df_av.at[57, "F"] = str(select_roof_story) # 屋頂突出物樓層數(隱藏行)
            df_av.at[57, "G"] = str(check_underground_public) # 地下層公設面積(隱藏行)
            df_av.at[57, "H"] = str(check_overhang_area) # 雨遮面積(隱藏行)
            df_av.at[58, "B"] = select_height_building # 建築物高度計算法(隱藏行)
            if select_ground_stairs == "1座樓梯": # 機電等5項優待面積(python value)
                data_electromechanical_5items = data_standard_volume*0.1
            else:
                data_electromechanical_5items = data_standard_volume*0.15
            df_av.at[25, "C"] = f"{round_decimal(data_electromechanical_5items, 2):.2f}" # 機電等5項優待面積(m2)
            df_av.at[25, "E"] = f"{round_decimal(data_electromechanical_5items*0.3025, 2):.2f}" # 機電等5項優待面積(坪)
            if select_stairlobby_method == "自動計算": # 梯廳優待面積(python value)
                data_stairlobby_area = (
                    ((data_house_maxarea_a-data_arcade_area)*0.1) + ((data_living_volume + data_electromechanical_5items -
                    (data_house_maxarea_a-data_arcade_area))/0.95)*0.05
                )
            else:
                data_stairlobby_area = 0.0
            df_av.at[26, "C"] = f"{round_decimal(data_stairlobby_area, 2):.2f}" # 梯廳優待面積(m2)
            df_av.at[26, "E"] = f"{round_decimal(data_stairlobby_area*0.3025, 2):.2f}" # 梯廳優待面積(坪)
            data_sumup_1to15 = (
                data_living_volume + 
                round(data_ground_parkingarea, 2) + 
                round(data_electromechanical_5items, 2) + 
                round(data_stairlobby_area, 2)
            ) # [1]-[15] 合計面積(python value)
            df_av.at[27, "C"] = f"{round_decimal(data_sumup_1to15, 2):.2f}" # [1]-[15] 合計面積(m2)
            df_av.at[27, "E"] = f"{round_decimal(data_sumup_1to15*0.3025, 2):.2f}" # [1]-[15] 合計面積(坪)
            if  data_house_maxarea_a*0.125 < 25 : # 屋突物允建面積(python value)
                data_roofhouse_area = 25 * select_roof_story 
            else:
                data_roofhouse_area = data_house_maxarea_a * 0.125 * select_roof_story
            df_av.at[29, "C"] = f"{round_decimal(data_roofhouse_area, 2):.2f}" # 屋突物允建面積(m2), 28行為騎樓
            df_av.at[29, "E"] = f"{round_decimal(data_roofhouse_area*0.3025, 2):.2f}" # 屋突物允建面積(坪)
            data_sumup_1to17 = (
                data_sumup_1to15 +
                round(data_arcade_area, 2) + 
                round(data_roofhouse_area, 2)
            )# [1]-[17] 合計面積(python value)
            df_av.at[30, "C"] = f"{round_decimal(data_sumup_1to17, 2):.2f}" # [1]-[17] 合計面積(m2)
            df_av.at[30, "E"] = f"{round_decimal(data_sumup_1to17*0.3025, 2):.2f}" # [1]-[17] 合計面積(坪)
            df_av.at[42, "C"] = f"{round_decimal(data_adding_parking_award, 2):.2f}" # 增設停車獎勵(0.00%)
            df_av.at[56, "F"] = str(show_parking_B_area) # 是否有兩類(B)以上停車位計算標準
            df_av.at[43, "C"] = f"{round_decimal(data_parking_A_std, 2):.2f}" # 法定汽車位標準(A)面積(m2)
            df_av.at[44, "C"] = f"{round_decimal(data_parking_B_std, 2):.2f}" # 法定汽車位標準(B)面積(m2)
            df_av.at[43, "G"] = f"{round_decimal(data_parking_MA_std, 2):.2f}" # 法定機車位標準(A)面積(m2)
            df_av.at[44, "G"] = f"{round_decimal(data_parking_MB_std, 2):.2f}" # 法定機車位標準(B)面積(m2)
            df_av.at[42, "E"] = data_name_parking_B # 第二類計算停車位標準之使用類別(名稱)
            df_av.at[42, "G"] = f"{round_decimal(data_parking_B_area, 2):.2f}" # 第二類停車位計算類別之總面積(m2)
            df_av.at[56, "G"] = str(check_use_tech_regulation) # checkbox 依技術規則計算法定車位
            df_av.at[44, "A"] = f"{round_decimal(select_parking_exemption, 2):.2f}" # 技術規則免設停車位面積標準(m2)
            df_av.at[56, "H"] = str(check_parking_auto_calculation) # checkbox 自動計算法定車位
            if not check_parking_auto_calculation: # 手動輸入法定車位 
                df_av.at[45, "C"] = f"{round_decimal(data_parking_car_regulated, 0):.0f}" # 手動輸入法定汽車停車位數(輛)
                df_av.at[45, "G"] = f"{round_decimal(data_parking_motor_regulated, 0):.0f}" # 手動輸入法定機車停車位數(輛)
            else: # 自動計算法定車位
                if not check_use_tech_regulation: # 非使用技術規則
                    if data_parking_A_std == 0: # 汽車計算
                        data_parking_car_regulated = 0
                        st.error(f"⚠️ 法定汽車位標準(A)不應為 0")
                    else:                       
                        parking_car_A = math.ceil((data_sumup_1to15-data_parking_B_area)/data_parking_A_std)
                        if data_parking_B_std==0 or (data_parking_B_area!=0 and data_parking_B_std==0):
                            parking_car_B = 0
                        else:
                            parking_car_B = math.ceil(data_parking_B_area/data_parking_B_std)
                        data_parking_car_regulated = parking_car_A + parking_car_B # 汽車停車位(輛)(非使用技術規則)
                    
                        df_av.at[45, "C"] = f"{round_decimal(data_parking_car_regulated, 0):.0f}" # 自動計算入法定汽車停車位數(輛)(非技)
                else: # 使用技術規則
                    if data_parking_A_std==0:
                        data_parking_car_regulated = 0
                        st.error(f"⚠️ 法定汽車位標準(A)不應為 0")
                    elif data_parking_B_area!=0 and data_parking_B_std==0:                        
                        st.error(f"⚠️ 法定汽車位標準(B)不應為 0") 
                    else:
                        parking_car_A_area = max(data_sumup_1to15-data_parking_B_area, data_parking_B_area)-select_parking_exemption
                        if data_parking_B_area>=data_sumup_1to15-data_parking_B_area: 
                            parking_car_A_std=data_parking_B_std 
                        else:
                            parking_car_A_std=data_parking_A_std
                        parking_car_A = math.ceil(parking_car_A_area / parking_car_A_std)
                        if data_parking_B_area==0:
                            parking_car_B = 0
                        else:
                            parking_car_B_area = min(data_sumup_1to15-data_parking_B_area, data_parking_B_area)
                            if data_parking_B_area>=data_sumup_1to15-data_parking_B_area: 
                                parking_car_B_std=data_parking_A_std 
                            else:
                                parking_car_B_std=data_parking_B_std
                                parking_car_B = math.ceil(parking_car_B_area / parking_car_B_std)
                        data_parking_car_regulated = parking_car_A + parking_car_B # 汽車停車位(輛)(使用技術規則)
                        df_av.at[45, "C"] = f"{round_decimal(data_parking_car_regulated, 0):.0f}" # 自動計算入法定汽車停車位數(輛)(技)                        
                if data_parking_MA_std==0: # 機車計算
                    data_parking_motor_regulated = 0 
                else:
                    parking_motor_A = math.ceil((data_sumup_1to15-data_parking_B_area)/data_parking_MA_std)
                    if data_sumup_1to15==0 or (data_parking_B_area!=0 and data_parking_MB_std==0):
                        parking_motor_B = 0
                    else:
                        parking_motor_B= math.ceil(data_parking_B_area/data_parking_MB_std)
                    data_parking_motor_regulated = parking_motor_A + parking_motor_B # 機車停車位(輛)
                df_av.at[45, "G"] = f"{round_decimal(data_parking_motor_regulated, 0):.0f}" # 自動計算法定機車停車位數(輛)
            df_av.at[46, "C"] = f"{round_decimal(data_parking_car_self, 0):.0f}" # 自設汽車位(平面)數量(輛)
            df_av.at[47, "C"] = f"{round_decimal(data_parking_car_surf_award, 0):.0f}" # 獎勵汽車位(平面)數量(輛)
            df_av.at[48, "C"] = f"{round_decimal(data_parking_car_mach_award, 0):.0f}" # 獎勵汽車位(機械)數量(輛)
            data_sumup_car = (
                data_parking_car_regulated + data_parking_car_self + data_parking_car_surf_award + data_parking_car_surf_award
            ) # 設置總汽車位數量(python value)
            df_av.at[49, "C"] = f"{round_decimal(data_sumup_car, 0):.0f}" # 設置總汽車位數量(輛)
            df_av.at[46, "G"] = f"{round_decimal(data_parking_motor_award, 0):.0f}" # 獎獎勵機車位數量(輛)
            data_sumup_motor = data_parking_motor_regulated + data_parking_motor_award # 設置總機車位數量(python value)
            df_av.at[49, "G"] = f"{round_decimal(data_sumup_motor, 0):.0f}" # 設置總機車位數量(輛)
            df_av.at[50, "C"] = f"{round_decimal(data_parking_truck, 0):.0f}" # 設置總裝卸位數量(輛)
            if select_underground_method == "建蔽率1.1倍": # 地下層開挖率(python value)
                data_underground_rate = data_house_coverage/100*1.1
            elif select_underground_method == "建蔽率1.2倍":
                data_underground_rate = data_house_coverage/100*1.2
            elif select_underground_method == "建蔽率1.3倍":
                data_underground_rate = data_house_coverage/100*1.3
            elif select_underground_method == "建蔽率1.4倍":
                data_underground_rate = data_house_coverage/100*1.4
            elif select_underground_method == "建蔽率1.5倍":
                data_underground_rate = data_house_coverage/100*1.5
            elif select_underground_method == "建蔽率1.6倍":
                data_underground_rate = data_house_coverage/100*1.6
            elif select_underground_method == "建蔽率1.7倍":
                data_underground_rate = data_house_coverage/100*1.7
            elif select_underground_method == "建蔽率1.8倍":
                data_underground_rate = data_house_coverage/100*1.8
            elif select_underground_method == "建蔽率1.9倍":
                data_underground_rate = data_house_coverage/100*1.9
            elif select_underground_method == "山坡地限制公式":
                data_underground_rate = ((1+ data_house_coverage/100)*data_use_sitearea/2)/data_use_sitearea
            else:
                pass # 使用 number_input 的資料
            df_av.at[34, "C"] = f"{round_decimal(data_underground_rate*100, 2):.2f}" # 地下層開挖率(00.00%)
            if check_underground_story: # 地下層樓層數計算
                pass # 使用 number_input 的資料
            else:
                data_underground_story = math.ceil(((40*data_sumup_car+4*data_sumup_motor)/0.85)/(data_use_sitearea*data_underground_rate))
            df_av.at[34, "F"] = f"地下{round_decimal(data_underground_story, 0):.0f}層" # 地下層樓層數(層)
            df_av.at[31, "H"] = f"{round_decimal(data_minor_public, 2):.2f}㎡" # 當層小公面積(㎡)
            if check_undergroundarea_method: # 地下層總面積(python value)
                pass # 使用 number_input 的資料
            else:
                data_undergroundarea = 40*data_sumup_car+4*data_sumup_motor+(40*data_sumup_car+4*data_sumup_motor)/9+data_minor_public*data_underground_story
            df_av.at[31, "C"] = f"{round_decimal(data_undergroundarea, 2):.2f}" # 地下層總面積(m2)
            df_av.at[31, "E"] = f"{round_decimal(data_undergroundarea*0.3025, 2):.2f}" # 地下層總面積(坪)
            if check_ground_story: # 地上層樓層數計算
                pass # 使用 number_input 的資料
            else:
                if data_arcade_area == 0:
                    data_ground_story = math.ceil(data_sumup_1to15/data_house_area)
                else:
                    data_ground_story = math.ceil((data_sumup_1to15-data_house_area+data_arcade_area)/data_house_area)+1 
            df_av.at[34, "G"] = f"地上{round_decimal(data_ground_story, 0):.0f}層" # 地上層樓層數(層)
            if select_balconyarea_method == "有共用梯廳": # 陽台允建面積(python value)
                data_balconyarea =(data_sumup_1to15 - data_house_area) * 0.1
            else: # 陽台(無共用梯廳)
                if data_house_area*0.125 < 8 :
                    data_balconyarea = 8 * (data_ground_story - 1)
                else:
                    data_balconyarea = (data_sumup_1to15-data_house_area)*0.125
            df_av.at[32, "C"] = f"{round_decimal(data_balconyarea, 2):.2f}" # 陽台允建面積(m2)
            df_av.at[32, "E"] = f"{round_decimal(data_balconyarea*0.3025, 2):.2f}" # 陽台允建面積(坪)
            data_sumup_1to19 = (
                data_sumup_1to17 + 
                round(data_undergroundarea, 2) + 
                round(data_balconyarea, 2)
            ) # [1]-[19] 合計面積(python value)
            df_av.at[33, "C"] = f"{round_decimal(data_sumup_1to19, 2):.2f}" # [1]-[19] 合計面積(m2)
            df_av.at[33, "E"] = f"{round_decimal(data_sumup_1to19*0.3025, 2):.2f}" # [1]-[19] 合計面積(坪)
            
            
            df_av.at[34, "H"] = f"屋突{round_decimal(select_roof_story, 0):.0f}層" # 屋突層樓層數(層)
            data_groundstories_area = data_sumup_1to17 # 地面層總面積(python)
            df_av.at[35, "C"] = f"{round_decimal(data_groundstories_area, 2):.2f}" # 地面層總面積(m2)
            df_av.at[35, "E"] = f"{round_decimal(data_groundstories_area*0.3025, 2):.2f}" # 地面層總面積(坪)
            if check_underground_public: # 地下層公設面積(python)
                pass # 使用 number_input 的資料
            else:
                data_underground_public = 40*data_sumup_car*0.33+4*data_sumup_motor+(40*data_sumup_car+4*data_sumup_motor)/9+data_minor_public*data_underground_story
            df_av.at[36, "C"] = f"{round_decimal(data_underground_public, 2):.2f}" # 地下層公設面積(m2)
            df_av.at[36, "E"] = f"{round_decimal(data_underground_public*0.3025, 2):.2f}" # 地下層公設面積(坪)
            data_underground_public_ratio = data_underground_public / data_undergroundarea # 地下層公設比例(python value)
            df_av.at[36, "G"] = f"({round_decimal(data_underground_public_ratio, 4):.2%})" # 地下層公設比例(%)
            df_av.at[37, "C"] = f"{round_decimal(data_balconyarea, 2):.2f}" # 陽台總面積(m2)
            df_av.at[37, "E"] = f"{round_decimal(data_balconyarea*0.3025, 2):.2f}" # 陽台總面積(坪)
            if check_overhang_area: # 雨遮面積(python value)
                pass # 使用 number_input 的資料
            else:
                data_overhang_area = (data_sumup_1to15-data_house_area)*0.02
            df_av.at[38, "C"] = f"{round_decimal(data_overhang_area, 2):.2f}" # 雨遮面積(m2)
            df_av.at[38, "E"] = f"{round_decimal(data_overhang_area*0.3025, 2):.2f}" # 雨遮面積(坪)
            data_wallskin_area = (data_sumup_1to19-data_balconyarea)*0.017 # 牆外皮總面積(python value)
            df_av.at[39, "C"] = f"{round_decimal(data_wallskin_area, 2):.2f}" # 牆外皮總面積(m2)
            df_av.at[39, "E"] = f"{round_decimal(data_wallskin_area*0.3025, 2):.2f}" # 牆外皮總面積(坪)
            data_saleable_area = (
                round(data_groundstories_area, 2) + 
                round(data_underground_public, 2) +
                round(data_balconyarea, 2) +
                round(data_overhang_area, 2) +
                round(data_wallskin_area, 2)
            ) # 銷售面積(pythoh value)
            df_av.at[40, "C"] = f"{round_decimal(data_saleable_area, 2):.2f}" # 銷售面積(m2)
            df_av.at[40, "E"] = f"{round_decimal(data_saleable_area*0.3025, 2):.2f}" # 銷售面積(坪)
            data_land_use_efficiency_ratio = data_saleable_area/data_use_sitearea # 土地使用坪效比(pythoh value)
            df_av.at[41, "C"] = f"{round_decimal(data_land_use_efficiency_ratio, 2):.2f}" # 土地使用坪效比(兩位小數字串)
            df_av.at[51, "B"] = data_overview_project # 建築概要(文字)
            df_av.at[52, "H"] = f"{round_decimal(data_major_road, 2):.2f} m" # 面前道路寬度(m)
            df_av.at[53, "H"] = f"{round_decimal(data_major_road_setback, 2):.2f} m" # 建築物牆面退縮(m)
            if select_height_building == "自行輸入": # 建築物設計高度(m)(python value)
                pass # 使用 number_input 的資料
            elif select_height_building == "一層4.2m，樓上3.6m":
                data_height_building = 4.2 + round((data_ground_story-1)*3.6,2)
            elif select_height_building == "每層4.2m":
                data_height_building = round( data_ground_story*4.2,2)
            elif select_height_building =="每層4.0m":
                data_height_building = round( data_ground_story*4.0,2)
            elif select_height_building == "每層3.6m":
                data_height_building = round( data_ground_story*3.6,2)
            elif select_height_building == "每層3.2m":
                data_height_building = round( data_ground_story*3.2,2)
            else: # "每層3.0m"
                data_height_building = round( data_ground_story*3.0,2)
            df_av.at[54, "H"] = f"{round_decimal(data_height_building, 2):.2f} m" # 建築物設計高度(m)(自行輸入)
            df_av.at[52, "B"] = select_height_limits_1 # 建築物高度限制(一)(名稱)            
            if select_height_limits_1 == "建築技術規則容積管制高度限制約︰": # 建築物高度限制(python)
                data_height_limits_1 = round((data_major_road+data_major_road_setback)*3.6,2) 
            elif select_height_limits_1 == "臺北市土管限制高度約(住)：":
                data_height_limits_1 = (data_major_road+data_major_road_setback)*1.5
            elif select_height_limits_1 == "臺北市土管限制高度約(商)：":
                data_height_limits_1 = (data_major_road+data_major_road_setback)*2 
            else: # "臺北市綜合設計放寬高度：" or "臺北市都市更新放寬高度：" or "臺北市危老放寬高度約："
                data_height_limits_1 = ( data_major_road/2+data_major_road_setback)*5
            df_av.at[52, "E"] = f"{round_decimal(data_height_limits_1, 2):.2f}" # 建築物高度限制(一)(m)
            df_av.at[53, "B"] = select_height_limits_2 # 建築物高度限制(二)(名稱)  
            if select_height_limits_2 == "航空或其他管制禁限建高度：": # 建築物高度限制(二)(python)
                pass # 使用 number_input 的資料
            elif select_height_limits_2 == "山坡地建築物高度限制︰":
                data_height_limits_2 = round((data_house_volume/data_house_coverage)*3.6*2,2) 
            else:
                data_height_limits_2 = "------"
            if data_height_limits_2 == "------":
                df_av.at[53, "E"] = data_height_limits_2 # 建築物高度限制(二)(------)
            else:
                df_av.at[53, "E"] = f"{round_decimal(data_height_limits_2, 2):.2f}" # 建築物高度限制(二)(m)
            if data_height_limits_2 != "------": # 設計高度限制(python value)
                data_height_limits_final = min(data_height_limits_1, data_height_limits_2)
            else:
                data_height_limits_final = data_height_limits_1
            df_av.at[54, "E"] = f"{round_decimal(data_height_limits_final, 2):.2f}" # 設計高度限制(m)
            data_public_total_ratio = (data_underground_public+data_minor_public*data_ground_story ) / data_saleable_area*100
            df_av.at[55, "C"] = f"{round_decimal(data_public_total_ratio, 2):.2f}" # 公設概估值(00.00%)
            df_av.at[6, "F"] = select_zone_mountains
            df_av.at[7, "F"] = select_zone_rivers
            df_av.at[8, "F"] = select_zone_militaries
            df_av.at[4, "H"] = select_zone_envirement
            df_av.at[5, "H"] = select_zone_floodctl
            df_av.at[6, "H"] = select_zone_airstation
            df_av.at[7, "H"] = select_zone_citydesign
            df_av.at[8, "H"] = select_zone_traffic

            st.session_state.df = df_av
            st.success("✅資料更新成功!")
        except Exception as e:
            st.error(f"❌ 資料錯誤：{e}")

    # 下載目前的 DataFrame 按鈕
    csv = st.session_state.df.to_csv(index=False).encode('utf-8')
    st.sidebar.download_button(
        label="📥 下載 CSV 備份作業資料",
        data=csv,
        file_name="my_dataframe.csv",
        mime="text/csv",
        on_click=escape_upload_switch    
    )

    # 上傳備份的 CSV 檔案按鈕 (更新 switch 打開時會跳過)
    uploaded = st.sidebar.file_uploader("📤 上傳備份 CSV 檔案", type=["csv"], accept_multiple_files=False, on_change=reset_selectbox)

    if uploaded and st.session_state.click_update_data == 0 and st.session_state.file_upload_refleshed == False: # 更新 switch 關閉才執行，on_change 觸發"上傳更新未完成"
        try:
            uploaded_df = pd.read_csv(uploaded)
            st.session_state.df = uploaded_df
            st.session_state.df.fillna('', inplace=True)
            st.sidebar.success("✅ 成功載入 CSV 檔案")
            import time
            time.sleep(1)
            st.session_state.click_upload_button = 1 # 上傳按鈕開啟
            st.session_state.file_upload_refleshed = True            
        except Exception as e:
            st.sidebar.error(f"❌ 載入失敗：{e}")


# 關閉更新 switch
st.session_state.click_update_data = 0
       
# 主畫面顯示資料表
if st.session_state.click_upload_button == 1:
    # st.title("📊 資料表展示")
    # st.dataframe(st.session_state.df, use_container_width=True)
    st.rerun() # 重跑一次更新輸入欄位與上傳檔案一樣     
else:
    # st.title("📊 資料表展示")
    # st.dataframe(st.session_state.df, use_container_width=True)
    pass


# 將 DataFrame 轉換成 HTML table，隱藏行不顯示[:-3]
html_table = st.session_state.df[0:-3].to_html(index=False, header=False, classes='table table-striped table-bordered', border=1) # 

# 合併儲存格
from bs4 import BeautifulSoup

def merge_cells_in_rows(html_table, merge_instructions):
    # 將 DataFrame 轉成 HTML
    html = html_table
    soup = BeautifulSoup(html, 'html.parser')

    # 找出所有資料列（排除表頭）
    # all_rows = soup.find_all('tr')[1:]  # 第 0 列是表頭, html 中 第 0 列是案名
    all_rows = soup.find_all('tr')  # 沒有表頭了, pd.to_html 已經 header=False

    # 將合併指令依照 row 分組，避免多次操作同一列造成錯誤
    from collections import defaultdict
    row_merges = defaultdict(list)
    for instr in merge_instructions:
        row_merges[instr['row']].append((instr['start_col'], instr['end_col']))

    for row_index, merge_ranges in row_merges.items():
        if row_index < len(all_rows):
            row = all_rows[row_index]
            cells = row.find_all('td')

            # 建立一個新的儲存格列表，準備重建整列
            new_cells = []
            skip_indices = set()

            for i in range(len(cells)):
                if i in skip_indices:
                    continue

                # 檢查是否有合併範圍從這個欄位開始
                merge = next((rng for rng in merge_ranges if rng[0] == i), None)
                if merge:
                    start, end = merge
                    if end < len(cells):
                        merged_text = ' '.join(cells[j].text for j in range(start, end + 1))
                        new_td = soup.new_tag('td', colspan=str(end - start + 1))
                        new_td.string = merged_text
                        new_cells.append(new_td)
                        skip_indices.update(range(start, end + 1))
                    else:
                        # 範圍超出欄位數，略過
                        new_cells.append(cells[i])
                else:
                    new_cells.append(cells[i])

            # 清空原列並加入新儲存格(更新或沒更新 row)
            row.clear()
            for cell in new_cells:
                row.append(cell)

    return str(soup)

# 合併指令：多段欄位合併(依 index 順序，非名稱)
merge_instructions = [
    {'row': 0, 'start_col': 1, 'end_col': 6},  
    {'row': 1, 'start_col': 2, 'end_col': 7},  
    {'row': 2, 'start_col': 2, 'end_col': 7}, 
    {'row': 3, 'start_col': 2, 'end_col': 7},
    {'row': 6, 'start_col': 2, 'end_col': 3},
    {'row': 40, 'start_col': 6, 'end_col': 7},
    {'row': 42, 'start_col': 4, 'end_col': 5},
    {'row': 43, 'start_col': 4, 'end_col': 5},
    {'row': 44, 'start_col': 4, 'end_col': 5},
    {'row': 45, 'start_col': 4, 'end_col': 5},
    {'row': 46, 'start_col': 4, 'end_col': 5},
    {'row': 47, 'start_col': 4, 'end_col': 5},
    {'row': 48, 'start_col': 4, 'end_col': 5},
    {'row': 49, 'start_col': 4, 'end_col': 5},
    {'row': 50, 'start_col': 4, 'end_col': 5},
    {'row': 51, 'start_col': 1, 'end_col': 7},
    {'row': 52, 'start_col': 1, 'end_col': 3},
    {'row': 53, 'start_col': 1, 'end_col': 3},
    {'row': 54, 'start_col': 1, 'end_col': 3},
    {'row': 55, 'start_col': 4, 'end_col': 7}
    ]

# 產生合併後的 HTML 表格
html_table_merged = merge_cells_in_rows(html_table, merge_instructions)

# 於 td 中設定折行(第2欄)與不折行(其他欄)
soup = BeautifulSoup(html_table_merged, 'html.parser')
table = soup.find('table')

# 遍歷每一列
for tr in table.find_all('tr'):
    tds = tr.find_all('td')
    for i, td in enumerate(tds):
        if i == 1:
            # 第二欄：允許折行及 padding 設定
            td['style'] = 'white-space: normal; word-break: break-word; padding: 0px 10px;'
        else:
            # 其他欄：禁止折行 padding 設定
            td['style'] = 'white-space: nowrap; overflow: hidden; text-overflow: ellipsis; padding: 0px 10px;'

# 輸出修改後的 HTML
modified_nowrap_html = str(soup)

# 添加 CSS 樣式(表頭 th 已在 pd 輸出時 header=False 刪除了，又回復了，合併儲存格 Row 會少 1)
html_with_style = f"""
<style>    
    
    /* 表格預設值 */
    .table {{
        width: 100%; /* auto */
        border-collapse: collapse;
        border: none !important;
        margin: 0px auto;
        table-layout: auto; /* flex auto fixed*/
        color: black;
        font-size: 14px;        
        font-family: "Source Sans", sans-serif;
    }}

    /* 不要顯示格線 */
    td {{
        border: none !important;
    }}

    /* 列印時用字體大小 */
    @media print {{

        .table {{
            width: 100%; /* auto */
            border-collapse: collapse;
            margin: 0px auto;
            table-layout: auto; /* flex auto fixed*/
            color: black;
            /* font-size: 11.5px; (由 javascript 設定)*/
            font-family: "Source Sans", sans-serif;
        }}

        
        /* 檢查列印的元素 F12 */
        * {{
            /* outline: 1px dashed red; */
        }}

        /* 徹底隱藏不需要列印的元素 */
        nav, aside, footer {{
            display: none !important;
        }}
    }}

    /* 整體水平對齊預設值 */
    .table td:nth-child(1),
    .table td:nth-child(4),
    .table td:nth-child(6),
    .table td:nth-child(8) {{
        text-align: center;
    }}
    .table td:nth-child(3),
    .table td:nth-child(5) {{
        text-align: right;
    }}

    /* 個別水平對齊調整 */
    .table tr:nth-child(2) td:nth-child(3),
    .table tr:nth-child(3) td:nth-child(3),
    .table tr:nth-child(4) td:nth-child(3),
    .table tr:nth-child(7) td:nth-child(3),
    .table tr:nth-child(7) td:nth-child(4),
    .table tr:nth-child(7) td:nth-child(6),
    .table tr:nth-child(8) td:nth-child(5),
    .table tr:nth-child(9) td:nth-child(5),
    .table tr:nth-child(43) td:nth-child(5),
    .table tr:nth-child(44) td:nth-child(5),
    .table tr:nth-child(45) td:nth-child(5),
    .table tr:nth-child(46) td:nth-child(5),
    .table tr:nth-child(47) td:nth-child(5),
    .table tr:nth-child(48) td:nth-child(5),
    .table tr:nth-child(49) td:nth-child(5),
    .table tr:nth-child(50) td:nth-child(5),
    .table tr:nth-child(51) td:nth-child(5) {{
        text-align: left;
    }}

    .table tr:nth-child(7) td:nth-child(5),
    .table tr:nth-child(7) td:nth-child(7),
    .table tr:nth-child(12) td:nth-child(7),
    .table tr:nth-child(13) td:nth-child(7),
    .table tr:nth-child(14) td:nth-child(7),
    .table tr:nth-child(15) td:nth-child(7),
    .table tr:nth-child(16) td:nth-child(7),
    .table tr:nth-child(17) td:nth-child(7),
    .table tr:nth-child(18) td:nth-child(7),
    .table tr:nth-child(19) td:nth-child(7),
    .table tr:nth-child(20) td:nth-child(7),
    .table tr:nth-child(21) td:nth-child(7),
    .table tr:nth-child(22) td:nth-child(7),
    .table tr:nth-child(35) td:nth-child(5),
    .table tr:nth-child(35) td:nth-child(7) {{
        text-align: center;
    }}


    /* (行)開發計畫名稱 */
    .table tbody tr:nth-child(1) td:nth-child(2) {{
        font-weight: bold;
        color: black;
        white-space: nowrap;
    }}

    .table tbody tr:nth-child(1) td:nth-child(2) {{
        text-align: center;
    }}    
    
    /* 整體行高 (沒用，應該是 pandas 有設定，需用 beautifulsoup)*/
    .table th td {{
        /*padding: 2px 8px;  上下12px，左右8px */
    }}

    /* 行底色 */
    .table tr:nth-child(even) {{
        background-color: #f8f9fa !important;
    }}
    .table tr:nth-child(odd) {{
        background-color: #ffffff !important;
    }}
    .table tr:hover {{
        background-color: #e3f2fd !important;
        color: #000000 !important;
    }}
    
    /* 行左側彩色線 */
    .table tbody tr:nth-child(1) td:first-child,
    .table tbody tr:nth-child(2) td:first-child,
    .table tbody tr:nth-child(3) td:first-child,
    .table tbody tr:nth-child(4) td:first-child {{
        border-left: 12px solid #FFAB91 !important;
    }}
    .table tbody tr:nth-child(5) td:first-child,
    .table tbody tr:nth-child(6) td:first-child,
    .table tbody tr:nth-child(7) td:first-child,
    .table tbody tr:nth-child(8) td:first-child,
    .table tbody tr:nth-child(9) td:first-child,
    .table tbody tr:nth-child(10) td:first-child,
    .table tbody tr:nth-child(11) td:first-child {{
        border-left: 12px solid #90CAF9 !important;
    }}
    .table tbody tr:nth-child(12) td:first-child,
    .table tbody tr:nth-child(13) td:first-child,
    .table tbody tr:nth-child(14) td:first-child,
    .table tbody tr:nth-child(15) td:first-child,
    .table tbody tr:nth-child(16) td:first-child,
    .table tbody tr:nth-child(17) td:first-child,
    .table tbody tr:nth-child(18) td:first-child,
    .table tbody tr:nth-child(19) td:first-child,
    .table tbody tr:nth-child(20) td:first-child,
    .table tbody tr:nth-child(21) td:first-child,
    .table tbody tr:nth-child(22) td:first-child,
    .table tbody tr:nth-child(23) td:first-child,
    .table tbody tr:nth-child(24) td:first-child,
    .table tbody tr:nth-child(25) td:first-child,
    .table tbody tr:nth-child(26) td:first-child,
    .table tbody tr:nth-child(27) td:first-child,
    .table tbody tr:nth-child(28) td:first-child,
    .table tbody tr:nth-child(29) td:first-child,
    .table tbody tr:nth-child(30) td:first-child,
    .table tbody tr:nth-child(31) td:first-child,
    .table tbody tr:nth-child(32) td:first-child,
    .table tbody tr:nth-child(33) td:first-child,
    .table tbody tr:nth-child(34) td:first-child,
    .table tbody tr:nth-child(35) td:first-child {{
        border-left: 12px solid #A5D6A7 !important;
    }}
    .table tbody tr:nth-child(36) td:first-child,
    .table tbody tr:nth-child(37) td:first-child,
    .table tbody tr:nth-child(38) td:first-child,
    .table tbody tr:nth-child(39) td:first-child,
    .table tbody tr:nth-child(40) td:first-child,
    .table tbody tr:nth-child(41) td:first-child,
    .table tbody tr:nth-child(42) td:first-child {{
        border-left: 12px solid #CE93D8 !important;
    }}
    .table tbody tr:nth-child(43) td:first-child,
    .table tbody tr:nth-child(44) td:first-child,
    .table tbody tr:nth-child(45) td:first-child,
    .table tbody tr:nth-child(46) td:first-child,
    .table tbody tr:nth-child(47) td:first-child,
    .table tbody tr:nth-child(48) td:first-child,
    .table tbody tr:nth-child(49) td:first-child,
    .table tbody tr:nth-child(50) td:first-child,
    .table tbody tr:nth-child(51) td:first-child {{
        border-left: 12px solid #FFE082 !important;
    }}
    .table tbody tr:nth-child(52) td:first-child,
    .table tbody tr:nth-child(53) td:first-child,
    .table tbody tr:nth-child(54) td:first-child,
    .table tbody tr:nth-child(55) td:first-child,
    .table tbody tr:nth-child(56) td:first-child,
    .table tbody tr:nth-child(57) td:first-child,
    .table tbody tr:nth-child(58) td:first-child {{
        border-left: 12px solid #BCAAA4 !important;
    }}

    /* 表格底線(長底線) */
    .table tbody tr:nth-child(1) {{
        border-bottom: 3px solid #000000 !important;
    }}
    .table tbody tr:nth-child(4) {{
        border-bottom: 2.5px solid #000000 !important;
    }}
    .table tbody tr:nth-child(11) {{
        border-bottom: 2.5px solid #000000 !important;
    }}
    .table tbody tr:nth-child(35) {{
        border-bottom: 2.5px solid #000000 !important;
    }}
    .table tbody tr:nth-child(42) {{
        border-bottom: 2.5px solid #000000 !important;
    }}
    .table tbody tr:nth-child(51) {{
        border-bottom: 2.5px solid #000000 !important;
    }}
    /* (獎勵值底線) */
    .table tbody tr:nth-child(20) td:nth-child(7),
    .table tbody tr:nth-child(20) td:nth-child(8) {{
        border-bottom: 2px solid #B0BEC5 !important;
    }}
    /* (上下灰框線) */
    .table tbody tr:nth-child(24) td:nth-child(1),
    .table tbody tr:nth-child(24) td:nth-child(2),
    .table tbody tr:nth-child(24) td:nth-child(3),
    .table tbody tr:nth-child(24) td:nth-child(4),
    .table tbody tr:nth-child(24) td:nth-child(5),
    .table tbody tr:nth-child(24) td:nth-child(6),
    .table tbody tr:nth-child(24) td:nth-child(7),
    .table tbody tr:nth-child(24) td:nth-child(8),
    .table tbody tr:nth-child(28) td:nth-child(1),
    .table tbody tr:nth-child(28) td:nth-child(2),
    .table tbody tr:nth-child(28) td:nth-child(3),
    .table tbody tr:nth-child(28) td:nth-child(4),
    .table tbody tr:nth-child(28) td:nth-child(5),
    .table tbody tr:nth-child(28) td:nth-child(6),
    .table tbody tr:nth-child(28) td:nth-child(7),
    .table tbody tr:nth-child(28) td:nth-child(8),
    .table tbody tr:nth-child(31) td:nth-child(1),
    .table tbody tr:nth-child(31) td:nth-child(2),
    .table tbody tr:nth-child(31) td:nth-child(3),
    .table tbody tr:nth-child(31) td:nth-child(4),
    .table tbody tr:nth-child(31) td:nth-child(5),
    .table tbody tr:nth-child(31) td:nth-child(6),
    .table tbody tr:nth-child(31) td:nth-child(7),
    .table tbody tr:nth-child(31) td:nth-child(8),
    .table tbody tr:nth-child(34) td:nth-child(1),
    .table tbody tr:nth-child(34) td:nth-child(2),
    .table tbody tr:nth-child(34) td:nth-child(3),
    .table tbody tr:nth-child(34) td:nth-child(4),
    .table tbody tr:nth-child(34) td:nth-child(5),
    .table tbody tr:nth-child(34) td:nth-child(6),
    .table tbody tr:nth-child(34) td:nth-child(7),
    .table tbody tr:nth-child(34) td:nth-child(8),
    .table tbody tr:nth-child(41) td:nth-child(1),
    .table tbody tr:nth-child(41) td:nth-child(2),
    .table tbody tr:nth-child(41) td:nth-child(3),
    .table tbody tr:nth-child(41) td:nth-child(4),
    .table tbody tr:nth-child(41) td:nth-child(5),
    .table tbody tr:nth-child(41) td:nth-child(6),
    .table tbody tr:nth-child(41) td:nth-child(7),
    .table tbody tr:nth-child(41) td:nth-child(8),
    .table tbody tr:nth-child(50) td:nth-child(1),
    .table tbody tr:nth-child(50) td:nth-child(2),
    .table tbody tr:nth-child(50) td:nth-child(3),
    .table tbody tr:nth-child(50) td:nth-child(4),
    .table tbody tr:nth-child(50) td:nth-child(5),
    .table tbody tr:nth-child(50) td:nth-child(6),
    .table tbody tr:nth-child(50) td:nth-child(7) {{
        border-top: 2px solid #B0BEC5 !important;
        border-bottom: 2px solid #B0BEC5 !important;
    }}
    /* (右框線) */
    .table tbody tr:nth-child(5) td:nth-child(8),
    .table tbody tr:nth-child(6) td:nth-child(8),
    .table tbody tr:nth-child(7) td:nth-child(7),
    .table tbody tr:nth-child(8) td:nth-child(8),
    .table tbody tr:nth-child(9) td:nth-child(8),
    .table tbody tr:nth-child(24) td:nth-child(8),
    .table tbody tr:nth-child(28) td:nth-child(8),
    .table tbody tr:nth-child(31) td:nth-child(8),
    .table tbody tr:nth-child(34) td:nth-child(8),
    .table tbody tr:nth-child(41) td:nth-child(7),
    .table tbody tr:nth-child(44) td:nth-child(7),
    .table tbody tr:nth-child(45) td:nth-child(7),
    .table tbody tr:nth-child(50) td:nth-child(7),
    .table tbody tr:nth-child(53) td:nth-child(6),
    .table tbody tr:nth-child(54) td:nth-child(6),
    .table tbody tr:nth-child(55) td:nth-child(6) {{
        border-right: 2px solid #B0BEC5 !important;
    }}
    /* (上框線) */
    .table tbody tr:nth-child(7) td:nth-child(4),
    .table tbody tr:nth-child(7) td:nth-child(5),
    .table tbody tr:nth-child(44) td:nth-child(1),
    .table tbody tr:nth-child(44) td:nth-child(2),
    .table tbody tr:nth-child(44) td:nth-child(3),
    .table tbody tr:nth-child(44) td:nth-child(4),
    .table tbody tr:nth-child(44) td:nth-child(5),
    .table tbody tr:nth-child(44) td:nth-child(6),
    .table tbody tr:nth-child(44) td:nth-child(7),
    .table tbody tr:nth-child(53) td:nth-child(5),
    .table tbody tr:nth-child(53) td:nth-child(6) {{
        border-top: 2px solid #B0BEC5 !important;
    }}
    /* (下框線) */
    .table tbody tr:nth-child(9) td:nth-child(5),
    .table tbody tr:nth-child(9) td:nth-child(6),
    .table tbody tr:nth-child(9) td:nth-child(7),
    .table tbody tr:nth-child(9) td:nth-child(8),
    .table tbody tr:nth-child(45) td:nth-child(1),
    .table tbody tr:nth-child(45) td:nth-child(2),
    .table tbody tr:nth-child(45) td:nth-child(3),
    .table tbody tr:nth-child(45) td:nth-child(4),
    .table tbody tr:nth-child(45) td:nth-child(5),
    .table tbody tr:nth-child(45) td:nth-child(6),
    .table tbody tr:nth-child(45) td:nth-child(7),
    .table tbody tr:nth-child(55) td:nth-child(5),
    .table tbody tr:nth-child(55) td:nth-child(6) {{
        border-bottom: 2px solid #B0BEC5 !important;
    }}
    /* (左框線) */
    .table tbody tr:nth-child(5) td:nth-child(7),
    .table tbody tr:nth-child(6) td:nth-child(7),
    .table tbody tr:nth-child(7) td:nth-child(4),
    .table tbody tr:nth-child(8) td:nth-child(5),
    .table tbody tr:nth-child(9) td:nth-child(5),
    .table tbody tr:nth-child(53) td:nth-child(5),
    .table tbody tr:nth-child(54) td:nth-child(5),
    .table tbody tr:nth-child(55) td:nth-child(5) {{
        border-left: 2px solid #B0BEC5 !important;
    }}
        
    /* 讓表格在容器(div class A4)中居中 */
    .A4paper-container {{
        max-width: 794px; /* A4 wrapper */
        margin: 0 auto;
        padding: 0px 2px;
        background-color: white;
        box-shadow: 0 0 5px rgba(0,0,0,0.1);
    }}
    
</style>

<div class="A4paper-container">
    <div style="width:100%; font-size: 10px; color: gray;text-align: right; padding: 3px 0px ;">
        一般建築及危險老舊房屋重建獎勵容積量體評估表
    </div>
    {modified_nowrap_html}
    <div style="width:100%; font-size: 10px; color: gray;text-align: left; padding: 3px 5px;">
        提醒：危險及老舊房屋重建獎勵計畫於116年5月31日後停止接受申請， 解鑑華建築師 114-8-13 發布
    </div>
</div>

<!-- 針對不同瀏覽器設定列印字體大小 -->
<script>
    const ua = navigator.userAgent;
    let style = document.createElement("style");

    if (ua.includes("Chrome")) {{
        style.innerHTML = "@media print {{ .table {{ font-size: 12px !important; }} }}";
    }} else if (ua.includes("Firefox")) {{
        style.innerHTML = "@media print {{ .table {{ font-size: 13px !important; }} .A4paper-container {{transform: scaleY(0.99); transform-origin: top;}} }}";
    }} else {{
        style.innerHTML = "@media print {{ .table {{ font-size: 12px !important; }} }}";
    }}

    document.head.appendChild(style);
</script>

"""

# 顯示在 Streamlit

# st.markdown(html_with_style, unsafe_allow_html=True) # edge 與 chrome 有分頁與空白頁問題

components.html(html_with_style, height=1300) # 只有空白頁問題