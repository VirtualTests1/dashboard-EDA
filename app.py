import os, io
import pandas as pd
import plotly.express as px
import streamlit as st
from datetime import datetime
import json

# ========== Internationalization (i18n) ==========
TRANSLATIONS = {
    "en": {
        "page_title": "STC Insight",
        "main_title": "Exploratory Data Analysis Dashboard",
        "about_title": "About STC Insight",
        "about_section": "About",
        "about_desc1": "STC Insight is an interactive visual dashboard for analyzing booking and cost data within the <a href=\"https://smartourism.elpeef.com/\" target=\"_blank\">SmartTourismChain (STC)</a> ecosystem.",
        "about_desc2": "This dashboard is designed to help industry players, researchers, and developers explore tourism transaction data quickly and intuitively, from stay duration trends, total costs, to payment methods and transaction statuses.",
        "features_title": "Features:",
        "feature1": "Interactive charts",
        "feature2": "CSV, NDJSON & Excel support",
        "feature3": "Configurable delimiter & decimal",
        "feature4": "Auto-generated heatmaps",
        "feature5": "Debug Mode with data inspection",
        "apps_showcase": "Apps Showcase",
        "showcase_desc": "See all tools we have developed here:",
        "support_title": "Support & Contributors",
        "star_fork": "Star / Fork",
        "built_by": "Built with",
        "support_development": "Support the development of this project through:",
        "ui_version": "UI Version: v1.0 • Streamlit • Dark Theme",
        "download_template": "Download CSV Template",
        "preview_5_rows": "Preview 5 rows",
        "csv_delimiter": "CSV Delimiter",
        "decimal_separator": "Decimal Separator",
        "upload_dataset": "Upload booking dataset (CSV/NDJSON/XLSX)",
        "use_demo_data": "Use demo data (if available)",
        "use_demo_help": "Enable to load example dataset if not uploaded yet.",
        "clear_dataset": "Clear dataset (start fresh)",
        "csv_format_invalid": "CSV format invalid. Missing columns:",
        "extra_columns": "There are extra unrecognized columns:",
        "dataset_valid": "Dataset valid",
        "rows": "rows",
        "columns": "columns",
        "failed_read_file": "Failed to read file:",
        "loading_demo": "Loading demo data.",
        "no_data": "No data yet. Please upload CSV/NDJSON/XLSX according to the template, or enable **Use demo data**.",
        "visualization_settings": "Visualization Settings",
        "select_chart_type": "Select Chart Type",
        "x_axis": "X Axis",
        "y_axis": "Y Axis",
        "color_by": "Color By (optional)",
        "data_visualization": "Data Visualization",
        "heatmap_need_columns": "Need at least 2 numeric columns for Heatmap.",
        "no_numeric_columns": "No numeric columns.",
        "histogram_column": "Column (Histogram)",
        "pie_need_columns": "Need categorical and numeric columns for Pie chart.",
        "names_category": "Names (category)",
        "values_numeric": "Values (numeric)",
        "select_y_first": "Select Y axis first.",
        "quick_summary": "Quick Summary",
        "row_count": "Row count:",
        "correlation": "Correlation",
        "debug_mode": "Debug Mode",
        "debug_mode_help": "Show data types, memory usage, and detailed info",
        "debug_info_title": "Debug Information",
        "dataframe_shape": "DataFrame Shape",
        "memory_usage": "Memory Usage",
        "column_info": "Column Information",
        "column_name": "Column Name",
        "data_type": "Data Type",
        "non_null_count": "Non-Null Count",
        "null_count": "Null Count",
        "null_percentage": "Null %",
        "unique_values": "Unique Values",
        "memory": "Memory",
        "sample_values": "Sample Values",
        "total_memory": "Total Memory",
        "language": "Language",
        "chinese": "中文",
        "english": "English",
    },
    "zh": {
        "page_title": "STC Insight",
        "main_title": "探索性数据分析仪表板",
        "about_title": "关于 STC Insight",
        "about_section": "关于",
        "about_desc1": "STC Insight 是一个交互式可视化仪表板，用于分析 <a href=\"https://smartourism.elpeef.com/\" target=\"_blank\">SmartTourismChain (STC)</a> 生态系统中的预订和成本数据。",
        "about_desc2": "该仪表板旨在帮助行业从业者、研究人员和开发者快速直观地探索旅游交易数据，包括入住时长趋势、总费用、支付方式和交易状态等信息。",
        "features_title": "功能特性：",
        "feature1": "交互式图表",
        "feature2": "支持 CSV、NDJSON 和 Excel 格式",
        "feature3": "可配置分隔符和小数点",
        "feature4": "自动生成热力图",
        "feature5": "带数据检查功能的调试模式",
        "apps_showcase": "应用展示",
        "showcase_desc": "在此查看我们开发的所有工具：",
        "support_title": "支持与贡献者",
        "star_fork": "标星 / Fork",
        "built_by": "由",
        "support_development": "通过以下方式支持本项目的开发：",
        "ui_version": "UI 版本：v1.0 • Streamlit • 深色主题",
        "download_template": "下载 CSV 模板",
        "preview_5_rows": "预览 5 行数据",
        "csv_delimiter": "CSV 分隔符",
        "decimal_separator": "小数点分隔符",
        "upload_dataset": "上传预订数据集（CSV/NDJSON/XLSX）",
        "use_demo_data": "使用示例数据（如果有）",
        "use_demo_help": "如果尚未上传数据，启用此项加载示例数据集。",
        "clear_dataset": "清空数据集（重新开始）",
        "csv_format_invalid": "CSV 格式无效。缺少以下列：",
        "extra_columns": "存在无法识别的额外列：",
        "dataset_valid": "数据集有效",
        "rows": "行",
        "columns": "列",
        "failed_read_file": "读取文件失败：",
        "loading_demo": "正在加载示例数据。",
        "no_data": "暂无数据。请根据模板上传 CSV/NDJSON/XLSX 文件，或启用 **使用示例数据**。",
        "visualization_settings": "可视化设置",
        "select_chart_type": "选择图表类型",
        "x_axis": "X 轴",
        "y_axis": "Y 轴",
        "color_by": "按...着色（可选）",
        "data_visualization": "数据可视化",
        "heatmap_need_columns": "热力图需要至少 2 个数值列。",
        "no_numeric_columns": "没有数值列。",
        "histogram_column": "列（直方图）",
        "pie_need_columns": "饼图需要分类列和数值列。",
        "names_category": "名称（分类）",
        "values_numeric": "数值（数值列）",
        "select_y_first": "请先选择 Y 轴。",
        "quick_summary": "快速摘要",
        "row_count": "行数：",
        "correlation": "相关性",
        "debug_mode": "调试模式",
        "debug_mode_help": "显示数据类型、内存占用和详细信息",
        "debug_info_title": "调试信息",
        "dataframe_shape": "数据框形状",
        "memory_usage": "内存占用",
        "column_info": "列信息",
        "column_name": "列名",
        "data_type": "数据类型",
        "non_null_count": "非空计数",
        "null_count": "空值计数",
        "null_percentage": "空值占比",
        "unique_values": "唯一值",
        "memory": "内存",
        "sample_values": "示例值",
        "total_memory": "总内存",
        "language": "语言",
        "chinese": "中文",
        "english": "English",
    }
}

def _(key):
    """Get translation for current language."""
    return TRANSLATIONS.get(st.session_state.get("language", "zh"), TRANSLATIONS["zh"]).get(key, key)

# ========== Page Configuration (Early) ==========
st.set_page_config(
    page_title="STC Insight",
    page_icon="📊",
    layout="wide"
)

# ========== Language Selection State ==========
if "language" not in st.session_state:
    st.session_state["language"] = "zh"

# ========== Column Mapping (Indonesian -> English) ==========
COLUMN_MAPPING = {
    "ID_pemesanan": "booking_id",
    "nama_pengguna": "user_name",
    "email": "email",
    "nama_hotel": "hotel_name",
    "kota": "city",
    "check_in": "check_in",
    "check_out": "check_out",
    "durasi_inap": "stay_duration",
    "jumlah_kamar": "room_count",
    "harga_per_malam": "price_per_night",
    "total_biaya": "total_cost",
    "metode_pembayaran": "payment_method",
    "wallet_address": "wallet_address",
    "status_transaksi": "transaction_status",
    "timestamp_pemesanan": "booking_timestamp"
}

# Standard columns (English names)
EXPECTED_COLUMNS = list(COLUMN_MAPPING.values())

# ========== Initial State ==========
if "eda_df" not in st.session_state:
    st.session_state["eda_df"] = None

if "debug_mode" not in st.session_state:
    st.session_state["debug_mode"] = False

# ========== Helper Functions ==========
@st.cache_data
def build_template_csv() -> bytes:
    """Generate empty template (header only)."""
    return pd.DataFrame(columns=EXPECTED_COLUMNS).to_csv(index=False).encode("utf-8")

@st.cache_data
def load_demo_data() -> pd.DataFrame:
    """Load demo dataset from file if exists."""
    demo_filename = "Dataset_Pemesanan_Hotel_1000Baris.csv"
    if not os.path.exists(demo_filename):
        return pd.DataFrame(columns=EXPECTED_COLUMNS)
    df = pd.read_csv(demo_filename, sep=";")
    # Rename Indonesian columns to English if needed
    df = rename_columns_to_english(df)
    return df

def rename_columns_to_english(df: pd.DataFrame) -> pd.DataFrame:
    """Rename columns from Indonesian to English if they exist."""
    rename_dict = {}
    for id_col, en_col in COLUMN_MAPPING.items():
        if id_col in df.columns:
            rename_dict[id_col] = en_col
    if rename_dict:
        df = df.rename(columns=rename_dict)
    return df

def cast_column_types(df: pd.DataFrame) -> pd.DataFrame:
    """Cast column types for safe chart rendering."""
    date_columns = ["check_in", "check_out", "booking_timestamp"]
    numeric_columns = ["stay_duration", "room_count", "price_per_night", "total_cost"]
    
    for col in date_columns:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")
    
    for col in numeric_columns:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    
    return df

def validate_dataframe_columns(df: pd.DataFrame):
    """Check for missing and extra columns."""
    missing = [col for col in EXPECTED_COLUMNS if col not in df.columns]
    extra = [col for col in df.columns if col not in EXPECTED_COLUMNS]
    return missing, extra

def read_ndjson_file(file) -> pd.DataFrame:
    """Read NDJSON (Newline Delimited JSON) file."""
    records = []
    for line in file:
        try:
            if isinstance(line, bytes):
                line = line.decode("utf-8")
            record = json.loads(line.strip())
            records.append(record)
        except json.JSONDecodeError:
            continue
    df = pd.DataFrame(records)
    return rename_columns_to_english(df)

@st.cache_data
def read_user_uploaded_file(file, separator: str, decimal_char: str) -> pd.DataFrame:
    """Read user uploaded file based on extension."""
    filename_lower = file.name.lower()
    
    if filename_lower.endswith(".csv"):
        return pd.read_csv(file, sep=separator, decimal=decimal_char)
    elif filename_lower.endswith(".ndjson") or filename_lower.endswith(".jsonl"):
        return read_ndjson_file(file)
    elif filename_lower.endswith(".xlsx") or filename_lower.endswith(".xls"):
        return pd.read_excel(file)
    else:
        raise ValueError(f"Unsupported file format: {file.name}")

def get_debug_info(df: pd.DataFrame) -> dict:
    """Get debug information about the DataFrame."""
    info = {
        "shape": df.shape,
        "total_memory": df.memory_usage(deep=True).sum(),
        "columns": []
    }
    
    for col in df.columns:
        col_data = df[col]
        memory_usage = col_data.memory_usage(deep=True)
        non_null_count = col_data.notna().sum()
        null_count = col_data.isna().sum()
        null_percentage = (null_count / len(df)) * 100 if len(df) > 0 else 0
        
        sample_values_raw = col_data.dropna().unique()[:5]
        sample_values_str = [str(v) for v in sample_values_raw]
        sample_values_display = ", ".join(sample_values_str)
        
        info["columns"].append({
            "name": col,
            "dtype": str(col_data.dtype),
            "non_null_count": non_null_count,
            "null_count": null_count,
            "null_percentage": null_percentage,
            "unique_count": col_data.nunique(),
            "memory_usage": memory_usage,
            "sample_values": sample_values_display
        })
    
    return info

def format_memory(bytes_value: int) -> str:
    """Format bytes to human readable string."""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if bytes_value < 1024:
            return f"{bytes_value:.2f} {unit}"
        bytes_value /= 1024
    return f"{bytes_value:.2f} TB"

# ========== Health Check ==========
if st.query_params.get("ping") == "1":
    st.write("ok")
    st.stop()

# ========== Language Switcher in Sidebar ==========
with st.sidebar:
    st.markdown("---")
    language_option = st.radio(
        _("language"),
        ["zh", "en"],
        format_func=lambda x: _("chinese") if x == "zh" else _("english"),
        index=0 if st.session_state.get("language", "zh") == "zh" else 1,
        key="language_selector"
    )
    if language_option != st.session_state.get("language"):
        st.session_state["language"] = language_option
        st.rerun()

# ========== Logo and Header ==========
LOGO_URL = "https://i.imgur.com/7j5aq4l.png"
col1, col2 = st.columns([1, 4])
with col1:
    st.image(LOGO_URL, width=60)
with col2:
    st.markdown("## STC Insight")

st.title(f"📊 {_('main_title')}")

with st.expander(f"ℹ️ {_('about_title')}", expanded=False):
    st.markdown(f"""
    ## 📘 {_('about_section')}
    
    {_('about_desc1')}

    {_('about_desc2')}
    
    **{_('features_title')}**
    - {_('feature1')}  
    - {_('feature2')}  
    - {_('feature3')}  
    - {_('feature4')}
    - {_('feature5')}
    - [Dataset](https://github.com/mrbrightsides/dashboard-EDA)

    ## 🧩 {_('apps_showcase')}
    {_('showcase_desc')}
    [ELPEEF](https://showcase.elpeef.com/)

    ## 🙌 {_('support_title')}
    - ⭐ **{_('star_fork')}**: [GitHub repo](https://github.com/mrbrightsides/dashboard-eda)
    - {_('built_by')} 💙 by [Khudri](https://s.id/khudri)
    - {_('support_development')} 
      [💖 GitHub Sponsors](https://github.com/sponsors/mrbrightsides) • 
      [☕ Ko-fi](https://ko-fi.com/khudri) • 
      [💵 PayPal](https://www.paypal.com/paypalme/akhmadkhudri) • 
      [🍵 Trakteer](https://trakteer.id/akhmad_khudri)

    {_('ui_version')}
    </span>
    """, unsafe_allow_html=True)

# ========== Download Template + Upload Section ==========
top_container = st.container()
with top_container:
    col_download, col_spacer, col_preview = st.columns([1.2, 2, 1])
    with col_download:
        st.download_button(
            f"⬇️ {_('download_template')}",
            data=build_template_csv(),
            file_name="booking_template.csv",
            mime="text/csv",
            use_container_width=True,
        )
    with col_preview:
        preview_5 = st.checkbox(_("preview_5_rows"), value=True)

    col_delimiter, col_decimal = st.columns(2)
    with col_delimiter:
        delimiter = st.selectbox(_("csv_delimiter"), [",", ";", "\\t"], index=0)
    with col_decimal:
        decimal_sep = st.selectbox(_("decimal_separator"), [".", ","], index=0)

    uploaded_file = st.file_uploader(
        _("upload_dataset"),
        type=["csv", "ndjson", "jsonl", "xlsx", "xls"],
        accept_multiple_files=False
    )

# ========== Dataset Controls (Demo & Clear) ==========
col_demo, col_clear = st.columns([1, 1])
with col_demo:
    use_demo = st.toggle(
        _("use_demo_data"),
        value=False,
        help=_("use_demo_help")
    )
with col_clear:
    if st.button(f"🔄 {_('clear_dataset')}"):
        st.session_state["eda_df"] = None
        st.rerun()

# ========== Debug Mode Toggle ==========
debug_mode_enabled = st.checkbox(
    f"🔧 {_('debug_mode')}",
    value=st.session_state.get("debug_mode", False),
    help=_("debug_mode_help")
)
st.session_state["debug_mode"] = debug_mode_enabled

# ========== Load from Upload / Demo ==========
if uploaded_file is not None:
    try:
        actual_separator = delimiter if delimiter != "\\t" else "\t"
        df = read_user_uploaded_file(uploaded_file, separator=actual_separator, decimal_char=decimal_sep)
        # Rename columns if they are in Indonesian
        df = rename_columns_to_english(df)
        missing_cols, extra_cols = validate_dataframe_columns(df)
        
        if missing_cols:
            st.error(f"{_('csv_format_invalid')} {', '.join(missing_cols)}")
            st.stop()
        if extra_cols:
            st.warning(f"{_('extra_columns')} {', '.join(extra_cols)}")
        
        df = cast_column_types(df)
        st.session_state["eda_df"] = df
        st.success(f"{_('dataset_valid')} ✅ ({df.shape[0]} {_('rows')}, {df.shape[1]} {_('columns')})")
        if preview_5:
            st.dataframe(df.head(), use_container_width=True)
    except Exception as e:
        st.error(f"{_('failed_read_file')} {e}")

df = st.session_state["eda_df"]
if df is None and use_demo:
    demo_df = load_demo_data()
    if not demo_df.empty:
        st.session_state["eda_df"] = cast_column_types(demo_df)
        df = st.session_state["eda_df"]
        st.info(_("loading_demo"))
        if preview_5:
            st.dataframe(df.head(), use_container_width=True)

# ========== Empty State ==========
if df is None or df.empty:
    st.info(_("no_data"))
    st.stop()

# ========== Debug Mode Display ==========
if st.session_state.get("debug_mode"):
    with st.expander(f"🔍 {_('debug_info_title')}", expanded=True):
        debug_info = get_debug_info(df)
        
        col_shape, col_memory = st.columns(2)
        with col_shape:
            st.metric(_("dataframe_shape"), f"{debug_info['shape'][0]} × {debug_info['shape'][1]}")
        with col_memory:
            st.metric(_("total_memory"), format_memory(debug_info['total_memory']))
        
        st.subheader(f"📋 {_('column_info')}")
        
        debug_df = pd.DataFrame(debug_info['columns'])
        debug_df = debug_df.rename(columns={
            "name": _("column_name"),
            "dtype": _("data_type"),
            "non_null_count": _("non_null_count"),
            "null_count": _("null_count"),
            "null_percentage": _("null_percentage"),
            "unique_count": _("unique_values"),
            "memory_usage": _("memory"),
            "sample_values": _("sample_values")
        })
        debug_df[_("null_percentage")] = debug_df[_("null_percentage")].apply(lambda x: f"{x:.2f}%")
        debug_df[_("memory")] = debug_df[_("memory")].apply(format_memory)
        
        st.dataframe(debug_df, use_container_width=True)

# ========== Sidebar Visualization Settings ==========
st.sidebar.header(f"🔧 {_('visualization_settings')}")
chart_type = st.sidebar.selectbox(
    _("select_chart_type"),
    ["Scatter", "Bar", "Line", "Box", "Histogram", "Heatmap", "Pie"]
)

numeric_columns = df.select_dtypes(include="number").columns.tolist()
categorical_columns = df.select_dtypes(include=["object", "category"]).columns.tolist()
all_columns = df.columns.tolist()

# Default axis selections
default_x = numeric_columns[0] if numeric_columns else all_columns[0]
default_y = numeric_columns[1] if len(numeric_columns) > 1 else (numeric_columns[0] if numeric_columns else None)

x_axis = st.sidebar.selectbox(
    _("x_axis"), 
    numeric_columns if chart_type != "Pie" else all_columns, 
    index=0 if default_x in (numeric_columns if chart_type != "Pie" else all_columns) else 0
)
y_axis = None
if chart_type in ["Scatter", "Bar", "Line", "Box"]:
    y_axis = st.sidebar.selectbox(
        _("y_axis"), 
        numeric_columns, 
        index=(1 if default_y and default_y in numeric_columns else 0)
    )

color_option = st.sidebar.selectbox(_("color_by"), [None] + all_columns, index=0)

# ========== Plot Section ==========
st.subheader(f"🔥 {_('data_visualization')}")

def apply_color_option(kwargs):
    if color_option:
        kwargs["color"] = color_option
    return kwargs

if chart_type == "Heatmap":
    if len(numeric_columns) < 2:
        st.warning(_("heatmap_need_columns"))
    else:
        correlation = df[numeric_columns].corr()
        fig = px.imshow(correlation, text_auto=True, color_continuous_scale="RdBu_r", zmin=-1, zmax=1)
        st.plotly_chart(fig, use_container_width=True)

elif chart_type == "Histogram":
    if not numeric_columns:
        st.warning(_("no_numeric_columns"))
    else:
        hist_col = st.sidebar.selectbox(_("histogram_column"), numeric_columns)
        fig = px.histogram(df, x=hist_col, **apply_color_option({}))
        st.plotly_chart(fig, use_container_width=True)

elif chart_type == "Pie":
    if not categorical_columns or not numeric_columns:
        st.warning(_("pie_need_columns"))
    else:
        names_col = st.sidebar.selectbox(_("names_category"), categorical_columns)
        values_col = st.sidebar.selectbox(_("values_numeric"), numeric_columns)
        fig = px.pie(df, names=names_col, values=values_col)
        st.plotly_chart(fig, use_container_width=True)

else:
    # Scatter / Bar / Line / Box
    if y_axis is None:
        st.warning(_("select_y_first"))
    else:
        hover_cols = [c for c in ["booking_id", "hotel_name", "city", "payment_method", "transaction_status"] if c in df.columns]
        common_kwargs = apply_color_option({"hover_data": hover_cols})
        
        if chart_type == "Scatter":
            fig = px.scatter(df, x=x_axis, y=y_axis, **common_kwargs)
        elif chart_type == "Bar":
            fig = px.bar(df, x=x_axis, y=y_axis, **common_kwargs)
        elif chart_type == "Line":
            fig = px.line(df, x=x_axis, y=y_axis, **common_kwargs)
        elif chart_type == "Box":
            fig = px.box(df, x=x_axis, y=y_axis, **common_kwargs)
        
        st.plotly_chart(fig, use_container_width=True)

# ========== Quick Summary ==========
with st.expander(f"ℹ️ {_('quick_summary')}"):
    st.write(f"{_('row_count')} **{len(df):,}**")
    if set(["stay_duration", "total_cost"]).issubset(df.columns):
        correlation_value = df[["stay_duration", "total_cost"]].corr().iloc[0, 1]
        st.write(f"{_('correlation')} *stay_duration ↔ total_cost*: **{correlation_value:.3f}**")
