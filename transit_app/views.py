import time
import random
import math
import datetime
from django.shortcuts import render
from django.http import JsonResponse

MAIN_CAMPUS = [25.0263, 121.5275]       
GUTING_STN = [25.0263, 121.5228]        
GONGGUAN_STN = [25.0131, 121.5341]      
GONGGUAN_CAMPUS = [25.0078, 121.5368]   

ROUTE_278_PATH = [MAIN_CAMPUS, GUTING_STN, GONGGUAN_STN, GONGGUAN_CAMPUS]

# Full Route 278 stops with coordinates [latitude, longitude]
ROUTE_278_STOPS = [
    {"id": 1, "name": "Jingfu St.", "coords": [24.996123, 121.537241]},
    {"id": 2, "name": "Xikou Elementary School", "coords": [24.994273, 121.537651]},
    {"id": 3, "name": "MRT Jingmei Station", "coords": [24.992497, 121.540445]},
    {"id": 4, "name": "Financial Park", "coords": [24.996841, 121.539824]},
    {"id": 5, "name": "Wanlong", "coords": [25.000306, 121.539498]},
    {"id": 6, "name": "MRT Wanlong Station", "coords": [25.002013, 121.539121]},
    {"id": 7, "name": "Wugong Elementary School (Roosevelt)", "coords": [25.005180, 121.536970]},
    {"id": 8, "name": "NTNU Gongguan Campus", "coords": [25.007675, 121.535805]},
    {"id": 9, "name": "MRT Gongguan Station", "coords": [25.012975, 121.534884]},
    {"id": 10, "name": "Taipower Building", "coords": [25.019056, 121.530327]},
    {"id": 11, "name": "MRT Taipower Building Station", "coords": [25.020379, 121.528348]},
    {"id": 12, "name": "Roosevelt-Pucheng Intersection", "coords": [25.023306, 121.525977]},
    {"id": 13, "name": "Roosevelt-Jinmen Intersection", "coords": [25.025219, 121.524458]},
    {"id": 14, "name": "MRT Guting Station (Heping)", "coords": [25.027063, 121.524317]},
    {"id": 15, "name": "NTNU Main Campus", "coords": [25.026908, 121.528026]},
    {"id": 16, "name": "NTNU Union Building", "coords": [25.026771, 121.530321]},
    {"id": 17, "name": "Wenzhou St. Intersection", "coords": [25.026600, 121.533039]},
    {"id": 18, "name": "Daan Forest Park", "coords": [25.026410, 121.535811]},
    {"id": 19, "name": "Longmen Junior High School (Heping)", "coords": [25.026362, 121.540114]},
    {"id": 20, "name": "Fuxing S. Rd. Intersection", "coords": [25.026135, 121.543456]},
    {"id": 21, "name": "National Taipei University of Education", "coords": [25.025686, 121.546372]},
    {"id": 22, "name": "Zanglong St.", "coords": [25.023471, 121.547196]},
    {"id": 23, "name": "Chenggong Public Housing", "coords": [25.026315, 121.548777]},
    {"id": 24, "name": "Daan Junior High School", "coords": [25.028913, 121.549114]},
    {"id": 25, "name": "Xinyi-Dunhua Intersection", "coords": [25.032644, 121.549168]},
    {"id": 26, "name": "Renai Junior High School (CPTC)", "coords": [25.037192, 121.549319]},
    {"id": 27, "name": "Anhe-Dunhua Intersection", "coords": [25.039606, 121.549377]},
    {"id": 28, "name": "MRT Zhongxiao Dunhua Station", "coords": [25.041531, 121.549444]},
    {"id": 29, "name": "Civic Boulevard Intersection", "coords": [25.045431, 121.549298]},
    {"id": 30, "name": "TTV", "coords": [25.047864, 121.551670]},
    {"id": 31, "name": "Meiren Village", "coords": [25.048202, 121.554471]},
    {"id": 32, "name": "Veterans Service Administration", "coords": [25.049442, 121.558362]},
    {"id": 33, "name": "Nanjing New Village", "coords": [25.052631, 121.558434]},
    {"id": 34, "name": "Tri-Service General Hospital Songshan Branch", "coords": [25.056844, 121.558694]},
    {"id": 35, "name": "Changshou Park", "coords": [25.059281, 121.560114]},
    {"id": 36, "name": "Jiankang New Town", "coords": [25.059864, 121.562306]},
    {"id": 37, "name": "Sanmin-Jiankang Intersection (Xisong HS)", "coords": [25.058319, 121.564531]},
    {"id": 38, "name": "Sanmin Rd.", "coords": [25.060124, 121.564619]},
    {"id": 39, "name": "Xindong St. Intersection", "coords": [25.060241, 121.567631]},
    {"id": 40, "name": "Minsheng Junior High School", "coords": [25.061763, 121.568442]},
    {"id": 41, "name": "Xinyi Village", "coords": [25.063162, 121.569421]},
    {"id": 42, "name": "Minquan Bridge", "coords": [25.063864, 121.572115]},
    {"id": 43, "name": "Times Square", "coords": [25.063219, 121.581056]},
    {"id": 44, "name": "Sanmin Junior High School", "coords": [25.064115, 121.585442]},
    {"id": 45, "name": "Neihu District Administration Center", "coords": [25.065411, 121.589874]},
    {"id": 46, "name": "National Defense Medical Center", "coords": [25.067306, 121.593202]},
    {"id": 47, "name": "TSGH Neihu Station", "coords": [25.069114, 121.593441]},
    {"id": 48, "name": "Jiangjun Ridge", "coords": [25.071642, 121.592631]},
    {"id": 49, "name": "St. Francis High School", "coords": [25.074311, 121.591244]},
    {"id": 50, "name": "Sec. 3, Chenggong Rd.", "coords": [25.077864, 121.591039]},
    {"id": 51, "name": "Huguang Market", "coords": [25.081115, 121.592431]},
    {"id": 52, "name": "MRT Neihu Station", "coords": [25.083462, 121.594314]},
]

# Build Route 278 path from stops
ROUTE_278_PATH_FULL = [stop["coords"] for stop in ROUTE_278_STOPS]
ROUTE_606_PATH = [GUTING_STN, GONGGUAN_STN, GONGGUAN_CAMPUS]

# Full Route 606 stops with coordinates [latitude, longitude]
ROUTE_606_STOPS = [
    {"id": 1, "name": "Wanfang Community", "coords": [24.998462, 121.564757]},
    {"id": 2, "name": "Wanfang Activity Center", "coords": [24.998492, 121.562725]},
    {"id": 3, "name": "Wanfang Elementary School", "coords": [24.997677, 121.561113]},
    {"id": 4, "name": "Wanfang No.6 Park", "coords": [24.995966, 121.560645]},
    {"id": 5, "name": "Wanli St. Intersection", "coords": [24.994361, 121.558319]},
    {"id": 6, "name": "Palm Springs Community", "coords": [24.995393, 121.557404]},
    {"id": 7, "name": "Wenshan Sports Center (Wanfang)", "coords": [24.996898, 121.556209]},
    {"id": 8, "name": "Taiwan Police College", "coords": [24.999059, 121.555543]},
    {"id": 9, "name": "MRT Wanfang Hospital Station", "coords": [24.999719, 121.553250]},
    {"id": 10, "name": "China University of Technology (Xinglong)", "coords": [25.000676, 121.549219]},
    {"id": 11, "name": "Xinglong Elementary School", "coords": [25.001150, 121.545719]},
    {"id": 12, "name": "Xingde Elementary School", "coords": [25.001602, 121.542245]},
    {"id": 13, "name": "Xinglong Market", "coords": [25.002244, 121.539361]},
    {"id": 14, "name": "Chingshin Academy", "coords": [25.002773, 121.536767]},
    {"id": 15, "name": "Xianguang Apartment", "coords": [25.003189, 121.534729]},
    {"id": 16, "name": "Jingming St. Intersection", "coords": [25.003975, 121.531201]},
    {"id": 17, "name": "Wugong Elementary School (Xinglong)", "coords": [25.005187, 121.531633]},
    {"id": 18, "name": "NTNU Gongguan Campus", "coords": [25.007675, 121.535805]},
    {"id": 19, "name": "MRT Gongguan Station", "coords": [25.012975, 121.534884]},
    {"id": 20, "name": "Taipower Building", "coords": [25.019056, 121.530327]},
    {"id": 21, "name": "MRT Taipower Building Station", "coords": [25.020379, 121.528348]},
    {"id": 22, "name": "Roosevelt-Pucheng Intersection", "coords": [25.023306, 121.525977]},
    {"id": 23, "name": "Roosevelt-Jinmen Intersection", "coords": [25.025219, 121.524458]},
    {"id": 24, "name": "MRT Guting Station (Heping)", "coords": [25.027063, 121.524317]},
    {"id": 25, "name": "Jinshan-Chaozhou Intersection", "coords": [25.028710, 121.526839]},
    {"id": 26, "name": "CPTC", "coords": [25.030582, 121.527351]},
    {"id": 27, "name": "MRT Dongmen Station (Jinshan)", "coords": [25.034360, 121.527188]},
    {"id": 28, "name": "Sec. 2, Renai Rd.", "coords": [25.038472, 121.527632]},
    {"id": 29, "name": "Jinshan-Taian Intersection", "coords": [25.040186, 121.527944]},
    {"id": 30, "name": "Changan-Xinsheng Intersection", "coords": [25.048995, 121.529881]},
    {"id": 31, "name": "Nanjing-Xinsheng Intersection", "coords": [25.051390, 121.530064]},
    {"id": 32, "name": "Jilin Elementary School", "coords": [25.055375, 121.529944]},
    {"id": 33, "name": "Zhongshan Senior Home", "coords": [25.058332, 121.530138]},
    {"id": 34, "name": "Minsheng E. Rd. Intersection", "coords": [25.058369, 121.529712]},
    {"id": 35, "name": "Jinzhou St. Intersection", "coords": [25.060790, 121.529729]},
    {"id": 36, "name": "Minquan-Jilin Intersection", "coords": [25.062483, 121.529806]},
    {"id": 37, "name": "MRT Zhongshan Elementary School Station", "coords": [25.063250, 121.529322]},
    {"id": 38, "name": "Daojiang High School of Nursing", "coords": [25.066497, 121.527953]},
    {"id": 39, "name": "Minzu E. Rd. Intersection", "coords": [25.068994, 121.525792]},
    {"id": 40, "name": "Jiantan", "coords": [25.075411, 121.525547]},
    {"id": 41, "name": "Ming Chuan University", "coords": [25.084795, 121.526154]},
    {"id": 42, "name": "Taipower Taipei North Branch", "coords": [25.090623, 121.526105]},
    {"id": 43, "name": "Shilin Official Residence (Zhongshan)", "coords": [25.093847, 121.527878]},
    {"id": 44, "name": "Fulin Bridge", "coords": [25.099195, 121.528434]},
    {"id": 45, "name": "Zhongcheng Park", "coords": [25.101783, 121.528456]},
    {"id": 46, "name": "Yunong Elementary School", "coords": [25.105151, 121.530396]},
    {"id": 47, "name": "Lanya New Village", "coords": [25.109038, 121.532326]},
    {"id": 48, "name": "Lanya Junior High School", "coords": [25.111818, 121.533036]},
    {"id": 49, "name": "Tianmu Baseball Stadium", "coords": [25.114757, 121.534293]},
    {"id": 50, "name": "Taipei Municipal Special Education School", "coords": [25.115865, 121.531742]},
    {"id": 51, "name": "Sanyugong Temple", "coords": [25.116644, 121.531123]},
    {"id": 52, "name": "Qifu Building", "coords": [25.117267, 121.527838]},
    {"id": 53, "name": "Qixian Building", "coords": [25.117769, 121.523992]},
    {"id": 54, "name": "Veterans General Hospital / First Police Brigade", "coords": [25.118991, 121.520448]},
]

# Build Route 606 path from stops
ROUTE_606_PATH = [stop["coords"] for stop in ROUTE_606_STOPS]

def get_bus_position_at_tick(route_stops, tick, offset=0, reverse=False):
    """Calculate bus position with station boarding stops, smooth LERP, and disappearance at terminal."""
    total_stops = len(route_stops)
    if total_stops == 0:
        return None

    # Spacing out stops: each segment takes 6 ticks (4 ticks moving, 2 ticks paused at stop)
    segment_duration = 6
    num_segments = total_stops - 1
    active_duration = num_segments * segment_duration  # Total transit ticks before terminal
    cycle_duration = 360  # Total simulation cycle ticks
    
    progress_cycle = (tick + offset) % cycle_duration
    
    # 1. If the bus reaches the terminal, it disappears (returns None)
    if progress_cycle >= active_duration:
        return None
        
    segment_idx = int(progress_cycle / segment_duration)
    segment_tick = progress_cycle % segment_duration
    
    # Identify segment stops based on direction
    if not reverse:
        start_idx = segment_idx
        end_idx = segment_idx + 1
    else:
        start_idx = (total_stops - 1) - segment_idx
        end_idx = (total_stops - 1) - (segment_idx + 1)
        
    start_stop = route_stops[min(max(start_idx, 0), total_stops - 1)]
    end_stop = route_stops[min(max(end_idx, 0), total_stops - 1)]
    
    # 2. Moving (ticks 0,1,2,3) vs Boarding/Paused (ticks 4,5)
    move_duration = 4.0
    if segment_tick < move_duration:
        t = segment_tick / move_duration
        lat = start_stop["coords"][0] + (end_stop["coords"][0] - start_stop["coords"][0]) * t
        lon = start_stop["coords"][1] + (end_stop["coords"][1] - start_stop["coords"][1]) * t
        return [lat, lon], "In Transit"
    else:
        # Paused at the next station stop for 2 ticks!
        return end_stop["coords"], f"PAUSED_AT_{end_stop['name']}"


class SimpleMQTTBroker:
    def __init__(self):
        self.retained_messages = {}  # topic -> payload dict
        self.logs = []  # store recent log lines (list of dict: {"time", "topic", "event", "payload"})
        self.subscriptions = {}  # client_id -> set of topic filters
        self.clients = set()

    def log(self, event_type, topic, message):
        timestamp = datetime.datetime.now().strftime("%H:%M:%S.%f")[:-3]
        log_entry = {
            "time": timestamp,
            "event": event_type,  # "PUBLISH", "SUBSCRIBE", "BROKER PROCESS", "CONN", "BROKER ALARM"
            "topic": topic,
            "message": message
        }
        self.logs.append(log_entry)
        if len(self.logs) > 100:
            self.logs.pop(0)

    def connect_client(self, client_id):
        if client_id not in self.clients:
            self.clients.add(client_id)
            self.log("CONN", "", f"Client '{client_id}' connected to MQTT Broker.")
            # Auto subscribe to processed topics for the client
            self.subscribe(client_id, "processed/bus/+")
            self.subscribe(client_id, "processed/stop/+/+")
            self.subscribe(client_id, "processed/corridor/status")

    def subscribe(self, client_id, topic_filter):
        if client_id not in self.subscriptions:
            self.subscriptions[client_id] = set()
        self.subscriptions[client_id].add(topic_filter)
        self.log("SUBSCRIBE", topic_filter, f"Client '{client_id}' subscribed to filter: '{topic_filter}'")

    def match_topic(self, topic, topic_filter):
        filter_parts = topic_filter.split('/')
        topic_parts = topic.split('/')
        
        for i, part in enumerate(filter_parts):
            if part == '#':
                return True
            if i >= len(topic_parts):
                return False
            if part != '+' and part != topic_parts[i]:
                return False
        return len(filter_parts) == len(topic_parts)

    def publish(self, topic, payload, retain=True):
        if retain:
            self.retained_messages[topic] = payload
        
        # Log the raw publishing event
        self.log("PUBLISH", topic, f"Raw message published by publisher node.")
        
        # If it's a raw bus telemetry feed, the broker acts on it and processes it!
        if topic.startswith("bus/raw/"):
            self.process_raw_bus(topic, payload)

    def process_raw_bus(self, topic, payload):
        parts = topic.split('/')
        if len(parts) < 5:
            return
        route = parts[2]
        direction = parts[3]
        bus_id = parts[4]
        
        tick = payload.get("tick")
        coords = payload.get("coords")
        offset = payload.get("offset")
        
        # Calculate delay and status using our broker intelligence
        seed = int(time.time())
        # We can seed it with the bus id hash and seed to make it reproducible but dynamic
        rng_seed = seed + hash(bus_id) % 10000
        rng = random.Random(rng_seed)
        
        delay = rng.randint(0, 600)
        net_delay = rng.randint(0, min(300, delay))
        
        # Determine status
        status_override = payload.get("status_override", "In Transit")
        if status_override.startswith("PAUSED_AT_"):
            stop_name = status_override.replace("PAUSED_AT_", "")
            status = f"PAUSED: {stop_name}"
        else:
            if delay > 300:
                status = "STUCK_AT_BERTH"
            elif delay > 120:
                status = "DELAYED"
            elif rng.random() < 0.05:
                status = "BLOCKED_BY_278"
            else:
                status = "In Transit"
            
        processed_payload = {
            "id": bus_id,
            "route": route,
            "coords": coords,
            "offset": offset,
            "delay": delay,
            "real_network_delay": net_delay,
            "status": status,
            "direction": direction
        }
        
        # Publish processed bus state to broker topic processed/bus/{id}
        processed_topic = f"processed/bus/{bus_id}"
        self.retained_messages[processed_topic] = processed_payload
        self.log("BROKER PROCESS", processed_topic, f"Processed raw telemetry for Bus '{bus_id}'. Status: {status}, Delay: {delay/60:.1f}m. Republished.")
        
        # Check if corridor is blocked (e.g. if any bus is BLOCKED_BY_278)
        any_blocked = False
        for k, v in self.retained_messages.items():
            if k.startswith("processed/bus/") and v.get("status") == "BLOCKED_BY_278":
                any_blocked = True
                break
        
        corridor_topic = "processed/corridor/status"
        severity = "CRITICAL" if any_blocked else "NORMAL"
        if self.retained_messages.get(corridor_topic, {}).get("severity") != severity:
            corridor_payload = {
                "name": "Roosevelt Rd Shared Bus Lane",
                "severity": severity
            }
            self.retained_messages[corridor_topic] = corridor_payload
            self.log("BROKER ALARM", corridor_topic, f"Corridor status changed to: {severity}.")

    def get_messages_for_client(self, client_id):
        client_subs = self.subscriptions.get(client_id, set())
        matched = {}
        for topic, payload in self.retained_messages.items():
            for filter_topic in client_subs:
                if self.match_topic(topic, filter_topic):
                    matched[topic] = payload
                    break
        return matched

broker = SimpleMQTTBroker()


def estimate_stop_telemetry(stop_coords, stop_id, route_id, buses, seed):
    """Estimate detailed stop telemetry including expected delay and real-time arrival prediction."""
    route_buses = [b for b in buses if b.get("route") == route_id]
    if not route_buses:
        return {
            "expected_delay_min": 0.0,
            "eta_min": 0.0,
            "eta_time": "N/A"
        }
    
    route_stops = ROUTE_278_STOPS if route_id == '278' else ROUTE_606_STOPS
    
    stop_idx = -1
    for i, s in enumerate(route_stops):
        if s["id"] == stop_id:
            stop_idx = i
            break
            
    if stop_idx == -1:
        return {
            "expected_delay_min": 0.0,
            "eta_min": 0.0,
            "eta_time": "N/A"
        }
        
    # Find nearest approaching bus
    approaching_bus = None
    min_stops_away = 999
    
    for b in route_buses:
        bus_nearest_stop = find_nearest_stop(b["coords"], route_stops)
        if not bus_nearest_stop:
            continue
        
        bus_stop_idx = -1
        for idx, s in enumerate(route_stops):
            if s["id"] == bus_nearest_stop["id"]:
                bus_stop_idx = idx
                break
                
        if bus_stop_idx == -1:
            continue
            
        direction = b.get("direction", "forward")
        if direction == "forward":
            if bus_stop_idx <= stop_idx:
                stops_away = stop_idx - bus_stop_idx
                if stops_away < min_stops_away:
                    min_stops_away = stops_away
                    approaching_bus = b
        else: # backward
            if bus_stop_idx >= stop_idx:
                stops_away = bus_stop_idx - stop_idx
                if stops_away < min_stops_away:
                    min_stops_away = stops_away
                    approaching_bus = b

    if not approaching_bus:
        # Fallback to closest physical bus
        approaching_bus = min(route_buses, key=lambda b: (stop_coords[0]-b["coords"][0])**2 + (stop_coords[1]-b["coords"][1])**2)
        bus_nearest_stop = find_nearest_stop(approaching_bus["coords"], route_stops)
        bus_stop_idx = 0
        if bus_nearest_stop:
            for idx, s in enumerate(route_stops):
                if s["id"] == bus_nearest_stop["id"]:
                    bus_stop_idx = idx
                    break
        min_stops_away = abs(stop_idx - bus_stop_idx)

    # Derived delay metrics from the approaching bus
    accumulated_delay_sec = approaching_bus.get("delay", 0)
    accumulated_delay_min = round(accumulated_delay_sec / 60.0, 1)
    
    # Base travel time under normal traffic is 0.5 minutes per stop segment
    base_travel_min = min_stops_away * 0.5
    eta_min = base_travel_min + accumulated_delay_min
    
    # Introduce small random variance
    rng = random.Random(seed + stop_id)
    eta_min += rng.uniform(-0.2, 0.2)
    eta_min = max(0.5, round(eta_min, 1))
    
    # Format expected arrival time using actual system time
    now = datetime.datetime.now()
    expected_arrival_time = now + datetime.timedelta(minutes=eta_min)
    eta_time_str = expected_arrival_time.strftime("%H:%M:%S")
    
    return {
        "expected_delay_min": accumulated_delay_min,
        "eta_min": eta_min,
        "eta_time": eta_time_str
    }


def find_nearest_stop(point, stops):
    """Return the nearest stop dict from stops to point (lat, lon)."""
    if not stops:
        return None
    px, py = point[0], point[1]
    best = None
    best_d = None
    for s in stops:
        sx, sy = s['coords'][0], s['coords'][1]
        d = (px - sx) ** 2 + (py - sy) ** 2
        if best is None or d < best_d:
            best = s
            best_d = d
    return best


def simulate_publishers(tick, seed):
    # Route 278: 4 forward + 4 backward publishers
    def publish_bus(bus_id, route, tick, offset, reverse):
        route_stops = ROUTE_278_STOPS if route == "278" else ROUTE_606_STOPS
        res = get_bus_position_at_tick(route_stops, tick, offset=offset, reverse=reverse)
        
        processed_topic = f"processed/bus/{bus_id}"
        if res is None:
            # Bus reached terminal: Clean up broker retained state so it disappears immediately!
            if processed_topic in broker.retained_messages:
                broker.retained_messages.pop(processed_topic, None)
                broker.log("BROKER PROCESS", processed_topic, f"Bus '{bus_id}' reached terminal. Disappeared from active fleet.")
            return
            
        coords, status = res
        broker.publish(f"bus/raw/{route}/{'backward' if reverse else 'forward'}/{bus_id}", {
            "tick": tick,
            "coords": coords,
            "offset": offset,
            "status_override": status
        })

    # Space out the 4 buses on each route with offsets of 45 ticks (aligned with 360 cycle duration)
    for i in range(4):
        offset = i * 45
        publish_bus(f"278-FWD-{i+1}", "278", tick, offset, False)
        publish_bus(f"278-BWD-{i+1}", "278", tick, offset, True)

    for i in range(4):
        offset = i * 45
        publish_bus(f"606-FWD-{i+1}", "606", tick, offset, False)
        publish_bus(f"606-BWD-{i+1}", "606", tick, offset, True)

    # Once bus positions are updated in the broker, compute and publish rich stop telemetry
    buses = [v for k, v in broker.retained_messages.items() if k.startswith("processed/bus/")]
    
    # Route 278 stops
    for stop in ROUTE_278_STOPS:
        telemetry = estimate_stop_telemetry(stop["coords"], stop["id"], "278", buses, seed)
        broker.publish(f"processed/stop/278/{stop['id']}", {
            "stop_id": stop["id"],
            "stop_name": stop["name"],
            "route": "278",
            "expected_delay_min": telemetry["expected_delay_min"],
            "eta_min": telemetry["eta_min"],
            "eta_time": telemetry["eta_time"]
        })

    # Route 606 stops
    for stop in ROUTE_606_STOPS:
        telemetry = estimate_stop_telemetry(stop["coords"], stop["id"], "606", buses, seed)
        broker.publish(f"processed/stop/606/{stop['id']}", {
            "stop_id": stop["id"],
            "stop_name": stop["name"],
            "route": "606",
            "expected_delay_min": telemetry["expected_delay_min"],
            "eta_min": telemetry["eta_min"],
            "eta_time": telemetry["eta_time"]
        })


def home_view(request):
    if request.GET.get('format') == 'geojson':
        client_id = request.GET.get('client_id', 'sub-frontend-client')
        broker.connect_client(client_id)
        
        seed = int(time.time())
        tick = seed % 360
        
        # Run simulation publishers (Buses publish raw data to Broker -> Broker processes & stores)
        simulate_publishers(tick, seed)
        
        # Read matching processed messages for the subscriber client
        client_messages = broker.get_messages_for_client(client_id)
        
        features = []
        
        # Parse Bus Features
        for topic, payload in client_messages.items():
            if topic.startswith("processed/bus/"):
                props = payload.copy()
                props["type"] = "bus"
                features.append({
                    "type": "Feature",
                    "properties": props,
                    "geometry": {
                        "type": "Point",
                        "coordinates": [props["coords"][1], props["coords"][0]] # GeoJSON long, lat
                    }
                })
            
            # Parse Stop Features
            elif topic.startswith("processed/stop/"):
                props = payload.copy()
                props["type"] = "stop"
                # Find the matching original stop to get its coords
                original_route_stops = ROUTE_278_STOPS if props["route"] == "278" else ROUTE_606_STOPS
                original_stop = next((s for s in original_route_stops if s["id"] == props["stop_id"]), None)
                if original_stop:
                    features.append({
                        "type": "Feature",
                        "properties": props,
                        "geometry": {
                            "type": "Point",
                            "coordinates": [original_stop["coords"][1], original_stop["coords"][0]] # GeoJSON: long, lat
                        }
                    })
        
        # Corridor path for 278
        if len(ROUTE_278_STOPS) > 0:
            features.append({
                "type": "Feature",
                "properties": {
                    "type": "corridor",
                    "route": "278",
                    "name": "Route 278 Path",
                    "severity": "NORMAL"
                },
                "geometry": {
                    "type": "LineString",
                    "coordinates": [[stop["coords"][1], stop["coords"][0]] for stop in ROUTE_278_STOPS]
                }
            })
            
        # Corridor path for 606
        if len(ROUTE_606_STOPS) > 0:
            # Check shared corridor status from broker
            corridor_status = client_messages.get("processed/corridor/status", {})
            severity = corridor_status.get("severity", "NORMAL")
            
            features.append({
                "type": "Feature",
                "properties": {
                    "type": "corridor",
                    "route": "606",
                    "name": "Route 606 Path",
                    "severity": severity
                },
                "geometry": {
                    "type": "LineString",
                    "coordinates": [[stop["coords"][1], stop["coords"][0]] for stop in ROUTE_606_STOPS]
                }
            })
            
        return JsonResponse({"type": "FeatureCollection", "features": features})
        
    return render(request, 'map.html')


def debug_view(request):
    seed = int(time.time())
    tick = seed % 360
    simulate_publishers(tick, seed)
    
    # Select default bus to inspect
    bus_id = request.GET.get('bus', '278-FWD-1')
    bus_topic = f"processed/bus/{bus_id}"
    bus = broker.retained_messages.get(bus_topic, {})
    
    if not bus:
        # Fallback to first available processed bus
        bus_keys = [k for k in broker.retained_messages.keys() if k.startswith("processed/bus/")]
        if bus_keys:
            bus = broker.retained_messages[bus_keys[0]]
        else:
            bus = {
                "id": bus_id,
                "route": "278",
                "coords": ROUTE_278_STOPS[0]["coords"],
                "delay": 0,
                "real_network_delay": 0,
                "status": "Unknown",
                "direction": "forward"
            }
            
    route_id = bus.get("route", "278")
    route_stops = ROUTE_278_STOPS if route_id == '278' else ROUTE_606_STOPS
    
    nearest_stop = find_nearest_stop(bus.get("coords", [0,0]), route_stops)
    nearest_expected_min = 0.0
    if nearest_stop:
        telemetry = estimate_stop_telemetry(nearest_stop["coords"], nearest_stop["id"], route_id, [bus], seed)
        nearest_expected_min = telemetry["expected_delay_min"]

    stops_predictions = []
    for s in route_stops:
        stop_topic = f"processed/stop/{route_id}/{s.get('id')}"
        stop_data = broker.retained_messages.get(stop_topic, {})
        stops_predictions.append({
            "id": s.get("id"),
            "name": s.get("name"),
            "expected_delay_min": stop_data.get("expected_delay_min", 0.0)
        })
    
    # Calculate stats
    bus_keys = [k for k in broker.retained_messages.keys() if k.startswith("processed/bus/")]
    stuck_count = sum(1 for k in bus_keys if broker.retained_messages[k].get("status") == "STUCK_AT_BERTH")
    blocked_count = sum(1 for k in bus_keys if broker.retained_messages[k].get("status") == "BLOCKED_BY_278")
    
    debug_info = {
        "tick": tick,
        "cycle_phase": "Normal (0-19)" if tick < 20 else "Incident (20-44)" if tick < 45 else "Recovery (45-59)",
        "broker_stats": {
            "retained_messages_count": len(broker.retained_messages),
            "clients_count": len(broker.clients),
            "active_subscriptions": sum(len(subs) for subs in broker.subscriptions.values()),
            "stuck_buses_count": stuck_count,
            "blocked_buses_count": blocked_count
        },
        "bus": {
            "id": bus["id"],
            "route": bus["route"],
            "status": bus["status"],
            "position": {
                "latitude": bus["coords"][0],
                "longitude": bus["coords"][1],
                "display": f"{bus['coords'][0]:.6f}, {bus['coords'][1]:.6f}"
            },
            "nearest_stop": {
                "id": nearest_stop["id"] if nearest_stop else "N/A",
                "name": nearest_stop["name"] if nearest_stop else "Unknown",
                "distance_km": round(((bus["coords"][0] - nearest_stop["coords"][0]) ** 2 + (bus["coords"][1] - nearest_stop["coords"][1]) ** 2) ** 0.5 * 111, 3) if nearest_stop else "N/A",
                "expected_delay_min": nearest_expected_min
            },
            "delays": {
                "total_delay_sec": bus["delay"],
                "total_delay_min": round(bus["delay"] / 60, 1),
                "network_delay_sec": bus["real_network_delay"],
                "network_delay_min": round(bus["real_network_delay"] / 60, 1),
                "traffic_delay_min": round((bus["delay"] - bus["real_network_delay"]) / 60, 1)
            }
        },
        "route_info": {
            "total_stops": len(route_stops),
            "first_stop": route_stops[0]["name"] if route_stops else "N/A",
            "last_stop": route_stops[-1]["name"] if route_stops else "N/A",
            "stops": stops_predictions
        }
    }
    
    return JsonResponse(debug_info)


def mqtt_logs_view(request):
    return JsonResponse({"logs": list(broker.logs)})
