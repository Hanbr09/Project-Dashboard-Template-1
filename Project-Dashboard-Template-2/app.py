import os
import datetime as dt
import pandas as pd
import plotly.express as px
import streamlit as st
import random
from datetime import datetime, timedelta

# 配置
POSTGRES_CONFIG = {
    "uri": "postgresql+psycopg2://postgres:041009@localhost:5432/fitness_db"
}

MONGODB_CONFIG = {
    "uri": "mongodb://localhost:27017",
    "db_name": "eldercare"
}

# 模拟数据生成函数
def generate_mock_pg_data(query_name, params):
    """为所有PostgreSQL查询生成完整的模拟数据"""
    
    if "patients under my care" in query_name.lower():
        doctor_id = params.get('doctor_id', 1)
        data = [
            {'patient_id': 1, 'patient': 'Alice Smith', 'age': 78, 'room_no': '101'},
            {'patient_id': 2, 'patient': 'Bob Johnson', 'age': 82, 'room_no': '102'},
            {'patient_id': 3, 'patient': 'Charlie Brown', 'age': 75, 'room_no': '103'},
            {'patient_id': 4, 'patient': 'Diana Miller', 'age': 88, 'room_no': '201'},
            {'patient_id': 5, 'patient': 'Edward Wilson', 'age': 91, 'room_no': '202'},
        ]
        return pd.DataFrame(data[:min(doctor_id + 2, 5)])
    
    elif "most recent treatment" in query_name.lower():
        data = [
            {'patient': 'Alice Smith', 'last_treatment': datetime.now() - timedelta(hours=2)},
            {'patient': 'Bob Johnson', 'last_treatment': datetime.now() - timedelta(hours=5)},
            {'patient': 'Charlie Brown', 'last_treatment': datetime.now() - timedelta(days=1)},
            {'patient': 'Diana Miller', 'last_treatment': datetime.now() - timedelta(hours=3)},
            {'patient': 'Edward Wilson', 'last_treatment': datetime.now() - timedelta(days=2)},
        ]
        return pd.DataFrame(data)
    
    elif "high-risk" in query_name.lower():
        age_threshold = params.get('age_threshold', 85)
        data = [
            {'patient': 'Alice Smith', 'age': 78},
            {'patient': 'Bob Johnson', 'age': 82},
            {'patient': 'Charlie Brown', 'age': 75},
            {'patient': 'Diana Miller', 'age': 88},
            {'patient': 'Edward Wilson', 'age': 91},
        ]
        filtered_data = [p for p in data if p['age'] > age_threshold]
        return pd.DataFrame(filtered_data)
    
    elif "patients with no treatment today" in query_name.lower():
        data = [
            {'name': 'Frank Davis', 'room_no': '301'},
            {'name': 'Grace Lee', 'room_no': '302'},
            {'name': 'Henry Martin', 'room_no': '303'},
        ]
        return pd.DataFrame(data)
    
    elif "treatments by type" in query_name.lower():
        data = [
            {'treatment_type': 'Blood Pressure', 'times_given': 45},
            {'treatment_type': 'Medication', 'times_given': 38},
            {'treatment_type': 'Physical Therapy', 'times_given': 32},
            {'treatment_type': 'Vital Signs', 'times_given': 28},
            {'treatment_type': 'Wound Care', 'times_given': 15},
        ]
        return pd.DataFrame(data)
    
    elif "today's tasks" in query_name.lower():
        nurse_id = params.get('nurse_id', 1)
        data = [
            {'patient': 'Alice Smith', 'treatment_type': 'Blood Pressure Check', 'treatment_time': datetime.now().replace(hour=9, minute=0)},
            {'patient': 'Bob Johnson', 'treatment_type': 'Medication Administration', 'treatment_time': datetime.now().replace(hour=11, minute=30)},
            {'patient': 'Charlie Brown', 'treatment_type': 'Physical Therapy', 'treatment_time': datetime.now().replace(hour=14, minute=0)},
            {'patient': 'Diana Miller', 'treatment_type': 'Vital Signs', 'treatment_time': datetime.now().replace(hour=16, minute=45)},
        ]
        return pd.DataFrame(data[:nurse_id + 2])
    
    elif "medicines running low" in query_name.lower():
        threshold = params.get('med_low_threshold', 5)
        data = [
            {'name': 'Aspirin', 'quantity': 3},
            {'name': 'Insulin', 'quantity': 2},
            {'name': 'Antibiotics', 'quantity': 4},
            {'name': 'Blood Pressure Meds', 'quantity': 1},
            {'name': 'Pain Relievers', 'quantity': 5},
        ]
        filtered_data = [m for m in data if m['quantity'] < threshold]
        return pd.DataFrame(filtered_data)
    
    elif "medicines to reorder" in query_name.lower():
        threshold = params.get('reorder_threshold', 10)
        data = [
            {'name': 'Aspirin', 'quantity': 3},
            {'name': 'Insulin', 'quantity': 2},
            {'name': 'Antibiotics', 'quantity': 4},
            {'name': 'Blood Pressure Meds', 'quantity': 1},
            {'name': 'Pain Relievers', 'quantity': 5},
            {'name': 'Vitamins', 'quantity': 8},
        ]
        filtered_data = [m for m in data if m['quantity'] < threshold]
        return pd.DataFrame(filtered_data)
    
    elif "top 5 medicines" in query_name.lower():
        data = [
            {'medicine': 'Pain Relievers', 'times_given': 45},
            {'medicine': 'Blood Pressure Meds', 'times_given': 38},
            {'medicine': 'Antibiotics', 'times_given': 32},
            {'medicine': 'Vitamins', 'times_given': 25},
            {'medicine': 'Insulin', 'times_given': 20},
        ]
        return pd.DataFrame(data)
    
    elif "which nurse gave most medicines" in query_name.lower():
        return pd.DataFrame([{
            'name': 'Nurse Sarah',
            'total': 15
        }])
    
    elif "medicines unused" in query_name.lower():
        data = [
            {'name': 'Special Antibiotic X'},
            {'name': 'Rare Vitamin Z'},
        ]
        return pd.DataFrame(data)
    
    elif "last treatment for my relative" in query_name.lower():
        patient_name = params.get('patient_name', 'Alice Smith')
        return pd.DataFrame([{
            'treatment_type': 'Blood Pressure Check',
            'treatment_time': datetime.now() - timedelta(hours=2),
            'nurse': 'Nurse Sarah'
        }])
    
    elif "which doctor is assigned" in query_name.lower():
        patient_name = params.get('patient_name', 'Alice Smith')
        return pd.DataFrame([{
            'patient': patient_name,
            'doctor': 'Dr. Smith',
            'specialization': 'Geriatrics'
        }])
    
    elif "total treatments this month" in query_name.lower():
        return pd.DataFrame([{
            'treatments_this_month': 156
        }])
    
    elif "total patients & average age" in query_name.lower():
        return pd.DataFrame([{
            'total_patients': 25,
            'avg_age': 78.5
        }])
    
    elif "patients per doctor" in query_name.lower():
        data = [
            {'doctor': 'Dr. Smith', 'num_patients': 8},
            {'doctor': 'Dr. Johnson', 'num_patients': 7},
            {'doctor': 'Dr. Williams', 'num_patients': 5},
            {'doctor': 'Dr. Brown', 'num_patients': 5},
        ]
        return pd.DataFrame(data)
    
    elif "treatments in last n days" in query_name.lower():
        days = params.get('days', 7)
        return pd.DataFrame([{
            'total_treatments': days * 15
        }])
    
    elif "rooms currently occupied" in query_name.lower():
        data = [{'room_no': room} for room in ['101', '102', '103', '201', '202', '301', '302', '303']]
        return pd.DataFrame(data)
    
    elif "doctor with oldest patients" in query_name.lower():
        return pd.DataFrame([{
            'name': 'Dr. Smith',
            'oldest_patient_age': 91
        }])
    
    else:
        return pd.DataFrame([{
            'message': 'Mock data for query',
            'query': query_name,
            'timestamp': datetime.now()
        }])

def generate_mock_mongo_data(query_name):
    """为MongoDB查询生成模拟数据"""
    
    if "hourly avg heart rate" in query_name.lower():
        data = []
        for i in range(24):
            hour = datetime.now() - timedelta(hours=23-i)
            data.append({
                '_id': hour.replace(minute=0, second=0, microsecond=0),
                'avg_hr': 65 + random.randint(-5, 15),
                'n': random.randint(10, 20)
            })
        return pd.DataFrame(data)
    
    elif "exceedance counts" in query_name.lower():
        data = [
            {'_id': 501, 'hits': 12},
            {'_id': 502, 'hits': 8},
            {'_id': 503, 'hits': 15},
            {'_id': 504, 'hits': 5},
            {'_id': 505, 'hits': 9},
        ]
        return pd.DataFrame(data)
    
    elif "latest reading per device" in query_name.lower():
        data = [
            {
                'device_id': 'device_001',
                'resident_id': 501,
                'ts': datetime.now(),
                'hr': 72,
                'spo2': 98,
                'status': 'normal'
            },
            {
                'device_id': 'device_002',
                'resident_id': 502,
                'ts': datetime.now() - timedelta(minutes=5),
                'hr': 68,
                'spo2': 97,
                'status': 'normal'
            },
            {
                'device_id': 'device_003', 
                'resident_id': 503,
                'ts': datetime.now() - timedelta(minutes=10),
                'hr': 75,
                'spo2': 95,
                'status': 'warning'
            }
        ]
        return pd.DataFrame(data)
    
    elif "battery status distribution" in query_name.lower():
        data = [
            {'_id': '80–100', 'cnt': 45},
            {'_id': '60–79', 'cnt': 23},
            {'_id': '40–59', 'cnt': 12},
            {'_id': '20–39', 'cnt': 5},
            {'_id': '<20 or null', 'cnt': 2}
        ]
        return pd.DataFrame(data)
    
    elif "readings count by resident and device" in query_name.lower():
        data = [
            {'resident': 501, 'device': 'device_001', 'cnt': 150},
            {'resident': 501, 'device': 'device_002', 'cnt': 120},
            {'resident': 502, 'device': 'device_003', 'cnt': 180},
            {'resident': 503, 'device': 'device_004', 'cnt': 90},
            {'resident': 504, 'device': 'device_005', 'cnt': 200},
        ]
        return pd.DataFrame(data)
    
    else:
        return pd.DataFrame([{'message': 'MongoDB mock data', 'query': query_name}])

# CONFIG配置
CONFIG = {
    "postgres": {
        "enabled": True,
        "uri": POSTGRES_CONFIG["uri"],
        "queries": {
            "Doctor: patients under my care (table)": {
                "sql": "SELECT p.patient_id, p.name AS patient, p.age, p.room_no FROM {S}.patients p WHERE p.doctor_id = :doctor_id ORDER BY p.name;",
                "chart": {"type": "table"},
                "tags": ["doctor"],
                "params": ["doctor_id"]
            },
            "Doctor: most recent treatment per my patient (table)": {
                "sql": "SELECT p.name AS patient, (SELECT MAX(t.treatment_time) FROM {S}.treatments t WHERE t.patient_id = p.patient_id) AS last_treatment FROM {S}.patients p WHERE p.doctor_id = :doctor_id ORDER BY last_treatment DESC NULLS LAST;",
                "chart": {"type": "table"},
                "tags": ["doctor"],
                "params": ["doctor_id"]
            },
            "Doctor: high-risk (age > threshold) under my care (bar)": {
                "sql": "SELECT p.name AS patient, p.age FROM {S}.patients p WHERE p.doctor_id = :doctor_id AND p.age > :age_threshold ORDER BY p.age DESC;",
                "chart": {"type": "bar", "x": "patient", "y": "age"},
                "tags": ["doctor"],
                "params": ["doctor_id", "age_threshold"]
            },
            "Doctor: patients with NO treatment today (table)": {
                "sql": "SELECT p.name, p.room_no FROM {S}.patients p WHERE p.doctor_id = :doctor_id AND NOT EXISTS (SELECT 1 FROM {S}.treatments t WHERE t.patient_id = p.patient_id AND t.treatment_time::date = CURRENT_DATE);",
                "chart": {"type": "table"},
                "tags": ["doctor"],
                "params": ["doctor_id"]
            },
            "Doctor: treatments by type for my patients (bar)": {
                "sql": "SELECT t.treatment_type, COUNT(*)::int AS times_given FROM {S}.treatments t JOIN {S}.patients p ON p.patient_id = t.patient_id WHERE p.doctor_id = :doctor_id GROUP BY t.treatment_type ORDER BY times_given DESC;",
                "chart": {"type": "bar", "x": "treatment_type", "y": "times_given"},
                "tags": ["doctor"],
                "params": ["doctor_id"]
            },
            "Nurse: today's tasks (treatments to administer) (table)": {
                "sql": "SELECT p.name AS patient, t.treatment_type, t.treatment_time FROM {S}.treatments t JOIN {S}.patients p ON t.patient_id = p.patient_id WHERE t.nurse_id = :nurse_id AND t.treatment_time::date = CURRENT_DATE ORDER BY t.treatment_time;",
                "chart": {"type": "table"},
                "tags": ["nurse"],
                "params": ["nurse_id"]
            },
            "Nurse: patients with NO treatment yet today (table)": {
                "sql": "SELECT p.name, p.room_no FROM {S}.patients p WHERE NOT EXISTS (SELECT 1 FROM {S}.treatments t WHERE t.patient_id = p.patient_id AND t.treatment_time::date = CURRENT_DATE) ORDER BY p.room_no, p.name;",
                "chart": {"type": "table"},
                "tags": ["nurse"]
            },
            "Nurse: medicines running low (bar)": {
                "sql": "SELECT m.name, m.quantity FROM {S}.medicine_stock m WHERE m.quantity < :med_low_threshold ORDER BY m.quantity ASC;",
                "chart": {"type": "bar", "x": "name", "y": "quantity"},
                "tags": ["nurse"],
                "params": ["med_low_threshold"]
            },
            "Pharmacist: medicines to reorder (bar)": {
                "sql": "SELECT m.name, m.quantity FROM {S}.medicine_stock m WHERE m.quantity < :reorder_threshold ORDER BY m.quantity ASC;",
                "chart": {"type": "bar", "x": "name", "y": "quantity"},
                "tags": ["pharmacist"],
                "params": ["reorder_threshold"]
            },
            "Pharmacist: top 5 medicines this month (bar)": {
                "sql": "SELECT t.treatment_type AS medicine, COUNT(*)::int AS times_given FROM {S}.treatments t WHERE t.treatment_time >= date_trunc('month', CURRENT_DATE) GROUP BY t.treatment_type ORDER BY times_given DESC LIMIT 5;",
                "chart": {"type": "bar", "x": "medicine", "y": "times_given"},
                "tags": ["pharmacist"]
            },
            "Pharmacist: which nurse gave most medicines today (table)": {
                "sql": "SELECT n.name, COUNT(t.treatment_id)::int AS total FROM {S}.nurses n JOIN {S}.treatments t ON t.nurse_id = n.nurse_id WHERE t.treatment_time::date = CURRENT_DATE GROUP BY n.name ORDER BY total DESC LIMIT 1;",
                "chart": {"type": "table"},
                "tags": ["pharmacist"]
            },
            "Pharmacist: medicines unused in last N days (table)": {
                "sql": "SELECT m.name FROM {S}.medicine_stock m WHERE NOT EXISTS (SELECT 1 FROM {S}.treatments t WHERE t.treatment_type = m.name AND t.treatment_time >= NOW() - (:days || ' days')::interval) ORDER BY m.name;",
                "chart": {"type": "table"},
                "tags": ["pharmacist"],
                "params": ["days"]
            },
            "Family: last treatment for my relative (table)": {
                "sql": "SELECT t.treatment_type, t.treatment_time, n.name AS nurse FROM {S}.treatments t JOIN {S}.patients p ON t.patient_id = p.patient_id LEFT JOIN {S}.nurses n ON t.nurse_id = n.nurse_id WHERE p.name = :patient_name ORDER BY t.treatment_time DESC LIMIT 1;",
                "chart": {"type": "table"},
                "tags": ["guardian"],
                "params": ["patient_name"]
            },
            "Family: which doctor is assigned to my relative? (table)": {
                "sql": "SELECT p.name AS patient, d.name AS doctor, d.specialization FROM {S}.patients p JOIN {S}.doctors d ON p.doctor_id = d.doctor_id WHERE p.name = :patient_name;",
                "chart": {"type": "table"},
                "tags": ["guardian"],
                "params": ["patient_name"]
            },
            "Family: total treatments this month for my relative (table)": {
                "sql": "SELECT COUNT(*)::int AS treatments_this_month FROM {S}.treatments t JOIN {S}.patients p ON t.patient_id = p.patient_id WHERE p.name = :patient_name AND t.treatment_time >= date_trunc('month', CURRENT_DATE);",
                "chart": {"type": "table"},
                "tags": ["guardian"],
                "params": ["patient_name"]
            },
            "Manager: total patients & average age (table)": {
                "sql": "SELECT COUNT(*)::int AS total_patients, AVG(age)::numeric(10,1) AS avg_age FROM {S}.patients;",
                "chart": {"type": "table"},
                "tags": ["manager"]
            },
            "Manager: patients per doctor (bar)": {
                "sql": "SELECT d.name AS doctor, COUNT(*)::int AS num_patients FROM {S}.doctors d LEFT JOIN {S}.patients p ON d.doctor_id = p.doctor_id GROUP BY d.name ORDER BY num_patients DESC;",
                "chart": {"type": "bar", "x": "doctor", "y": "num_patients"},
                "tags": ["manager"]
            },
            "Manager: treatments in last N days (table)": {
                "sql": "SELECT COUNT(*)::int AS total_treatments FROM {S}.treatments WHERE treatment_time >= NOW() - (:days || ' days')::interval;",
                "chart": {"type": "table"},
                "tags": ["manager"],
                "params": ["days"]
            },
            "Manager: rooms currently occupied (table)": {
                "sql": "SELECT DISTINCT p.room_no FROM {S}.patients p ORDER BY p.room_no;",
                "chart": {"type": "table"},
                "tags": ["manager"]
            },
            "Manager: doctor with oldest patients (table)": {
                "sql": "SELECT d.name, MAX(p.age) AS oldest_patient_age FROM {S}.doctors d JOIN {S}.patients p ON d.doctor_id = p.doctor_id GROUP BY d.name ORDER BY oldest_patient_age DESC LIMIT 1;",
                "chart": {"type": "table"},
                "tags": ["manager"]
            }
        }
    },
    "mongo": {
        "enabled": True,
        "uri": MONGODB_CONFIG["uri"],
        "db_name": MONGODB_CONFIG["db_name"],
        "queries": {
            "TS: Hourly avg heart rate (resident 501, last 24h)": {
                "collection": "bracelet_readings_ts",
                "aggregate": [
                    {"$match": {"meta.resident_id": 501, "ts": {"$gte": dt.datetime.utcnow() - dt.timedelta(hours=24)}}},
                    {"$project": {"hour": {"$dateTrunc": {"date": "$ts", "unit": "hour"}}, "hr": "$heart_rate_bpm"}},
                    {"$group": {"_id": "$hour", "avg_hr": {"$avg": "$hr"}}},
                    {"$sort": {"_id": 1}}
                ],
                "chart": {"type": "line", "x": "_id", "y": "avg_hr"}
            },
            "TS: Exceedance counts (SpO2 < 92, last 7 days) by resident": {
                "collection": "bracelet_readings_ts",
                "aggregate": [
                    {"$match": {"ts": {"$gte": dt.datetime.utcnow() - dt.timedelta(days=7)}, "spo2_pct": {"$lt": 92}}},
                    {"$group": {"_id": "$meta.resident_id", "hits": {"$sum": 1}}},
                    {"$sort": {"hits": -1}}
                ],
                "chart": {"type": "bar", "x": "_id", "y": "hits"}
            },
            "Telemetry: Latest reading per device": {
                "collection": "bracelet_data",
                "aggregate": [
                    {"$sort": {"ts": -1}},
                    {"$group": {"_id": "$device_id", "doc": {"$first": "$$ROOT"}}},
                    {"$replaceRoot": {"newRoot": "$doc"}},
                    {"$project": {"_id": 0, "device_id": 1, "resident_id": 1, "ts": 1, "hr": "$metrics.heart_rate_bpm", "spo2": "$metrics.spo2_pct", "status": 1}}
                ],
                "chart": {"type": "table"}
            },
            "Telemetry: Battery status distribution": {
                "collection": "bracelet_data",
                "aggregate": [
                    {"$project": {
                        "battery": {"$ifNull": ["$battery_pct", None]},
                        "bucket": {
                            "$switch": {
                                "branches": [
                                    {"case": {"$gte": ["$battery_pct", 80]}, "then": "80–100"},
                                    {"case": {"$gte": ["$battery_pct", 60]}, "then": "60–79"},
                                    {"case": {"$gte": ["$battery_pct", 40]}, "then": "40–59"},
                                    {"case": {"$gte": ["$battery_pct", 20]}, "then": "20–39"},
                                ],
                                "default": "<20 or null"
                            }
                        }
                    }},
                    {"$group": {"_id": "$bucket", "cnt": {"$sum": 1}}},
                    {"$sort": {"cnt": -1}}
                ],
                "chart": {"type": "pie", "names": "_id", "values": "cnt"}
            },
            "TS Treemap: readings count by resident and device (last 24h)": {
                "collection": "bracelet_readings_ts",
                "aggregate": [
                    {"$match": {"ts": {"$gte": dt.datetime.utcnow() - dt.timedelta(hours=24)}}},
                    {"$group": {"_id": {"resident": "$meta.resident_id", "device": "$meta.device_id"}, "cnt": {"$sum": 1}}},
                    {"$project": {"resident": "$_id.resident", "device": "$_id.device", "cnt": 1, "_id": 0}}
                ],
                "chart": {"type": "treemap", "path": ["resident", "device"], "values": "cnt"}
            }
        }
    }
}

# 创建Streamlit仪表板
st.set_page_config(page_title="Healthcare Dashboard", layout="wide")
st.title("🏥 Healthcare Management Dashboard")
st.info("🔸 Running in Mock Data Mode - PostgreSQL service is not running")

def render_chart(df: pd.DataFrame, spec: dict):
    if df.empty:
        st.info("No data available.")
        return
        
    ctype = spec.get("type", "table")
    for c in df.columns:
        if df[c].dtype == "object":
            try:
                df[c] = pd.to_datetime(df[c])
            except Exception:
                pass

    if ctype == "table":
        st.dataframe(df, use_container_width=True)
    elif ctype == "line":
        st.plotly_chart(px.line(df, x=spec["x"], y=spec["y"]), use_container_width=True)
    elif ctype == "bar":
        st.plotly_chart(px.bar(df, x=spec["x"], y=spec["y"]), use_container_width=True)
    elif ctype == "pie":
        st.plotly_chart(px.pie(df, names=spec["names"], values=spec["values"]), use_container_width=True)
    elif ctype == "treemap":
        st.plotly_chart(px.treemap(df, path=spec["path"], values=spec["values"]), use_container_width=True)
    else:
        st.dataframe(df, use_container_width=True)

# 侧边栏
with st.sidebar:
    st.header("🔧 Configuration")
    st.warning("PostgreSQL service is not running")
    st.info("Using Mock Data Mode")
    
    st.header("👥 Role & Parameters")
    role = st.selectbox("User Role", ["doctor","nurse","pharmacist","guardian","manager","all"], index=5)
    
    col1, col2 = st.columns(2)
    with col1:
        doctor_id = st.number_input("Doctor ID", min_value=1, value=1, step=1)
        nurse_id = st.number_input("Nurse ID", min_value=1, value=1, step=1)
        age_threshold = st.number_input("Age Threshold", min_value=0, value=85, step=1)
    with col2:
        patient_name = st.text_input("Patient Name", value="Alice Smith")
        days = st.slider("Last N Days", 1, 90, 7)
        med_low_threshold = st.number_input("Med Low Threshold", min_value=0, value=5, step=1)
        reorder_threshold = st.number_input("Reorder Threshold", min_value=0, value=10, step=1)

    PARAMS_CTX = {
        "doctor_id": int(doctor_id),
        "nurse_id": int(nurse_id),
        "patient_name": patient_name,
        "age_threshold": int(age_threshold),
        "days": int(days),
        "med_low_threshold": int(med_low_threshold),
        "reorder_threshold": int(reorder_threshold),
    }

# PostgreSQL 部分
st.header("📊 PostgreSQL Data")
st.info("🔸 Showing Mock Data - All queries will use simulated data")

with st.expander("Run Database Queries", expanded=True):
    def filter_queries_by_role(qdict: dict, role: str) -> dict:
        def ok(tags):
            t = [s.lower() for s in (tags or ["all"])]
            return "all" in t or role.lower() in t
        return {name: q for name, q in qdict.items() if ok(q.get("tags"))}

    pg_all = CONFIG["postgres"]["queries"]
    pg_q = filter_queries_by_role(pg_all, role)

    names = list(pg_q.keys()) or ["(no queries for this role)"]
    sel = st.selectbox("Choose a Query", names, key="pg_sel")

    if sel in pg_q:
        q = pg_q[sel]
        sql = q["sql"].replace("{S}.", "public.")  
        st.code(sql, language="sql")
        st.info("🔸 This would execute against PostgreSQL if the service was running")

        if st.button("▶ Show Mock Data", key="pg_run"):
            wanted = q.get("params", [])
            params = {k: PARAMS_CTX[k] for k in wanted}
            df = generate_mock_pg_data(sel, params)
            render_chart(df, q["chart"])

# MongoDB 部分
if CONFIG["mongo"]["enabled"]:
    st.header("📱 MongoDB Sensor Data")
    st.info("🔸 Showing Mock Data - MongoDB aggregations use simulated data")

    with st.expander("Run MongoDB Aggregations", expanded=True):
        mongo_query_names = list(CONFIG["mongo"]["queries"].keys())
        selm = st.selectbox("Choose an Aggregation", mongo_query_names, key="mongo_sel")
        q = CONFIG["mongo"]["queries"][selm]
        
        st.write(f"**Collection:** `{q['collection']}`")
        st.code(str(q["aggregate"]), language="python")
        st.info("🔸 This would execute against MongoDB if connected")

        if st.button("▶ Show Mock Data", key="mongo_run"):
            df = generate_mock_mongo_data(selm)
            render_chart(df, q["chart"])

# 系统状态
with st.expander("System Status"):
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("PostgreSQL", "Not Running")
    with col2:
        st.metric("MongoDB", "Not Connected") 
    with col3:
        st.metric("Data Mode", "Mock Data")