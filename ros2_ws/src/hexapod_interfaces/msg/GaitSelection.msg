uint8 TRIPOD = 0
uint8 RIPPLE = 1
uint8 WAVE = 2

std_msgs/Header header
uint8 gait
float64[3] probabilities   # [tripod, ripple, wave], sums to ~1.0
float64 confidence         # max(probabilities); safety filter gates on this
string model_version        # e.g. model file name + hash, for logging
float64 inference_ms
bool safety_override         # true if the safety filter changed the gait
string source                 # "model" | "rule_based" | "manual"

# Continuous part of the action (AI pipeline, 18 Dec 2026). NaN = "no opinion": locomotion_node
# keeps its own value (the rule-based source sets only the gait). Applied in AUTO mode only.
float64 stance_height_m      # body height command (m)
float64 step_height_m        # swing apex height command (m)
float64 speed_m_s            # forward speed cap (m/s): the operator's /cmd_vel is limited to it
