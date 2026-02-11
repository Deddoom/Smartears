from skidl import *

# Define power supply
vcc = Net('VCC')
gnd = Net('GND')

# Battery and booster circuit
battery = Part('Device', 'Battery', value='3.7V 1000mAh')
booster = Part('Power_Management', 'PAM2401', value='3.7V to 5V')

battery['+'] += booster['IN']
battery['-'] += gnd
booster['OUT'] += vcc
booster['GND'] += gnd

# Bluetooth module (JDY-23)
bt_module = Part('RF_Module', 'JDY-23', footprint='SMD')
bt_left = Net('BT_LEFT')
bt_right = Net('BT_RIGHT')

bt_module['VCC'] += vcc
bt_module['GND'] += gnd
bt_left += bt_module['TXD']
bt_right += bt_module['RXD']

# Low-Pass Filter for left channel
r1 = Part('Device', 'R', value='10k')
c1 = Part('Device', 'C', value='0.1uF')
filtered_left = Net('FILTERED_LEFT')

bt_left += r1[1]
r1[2] += c1[1]
c1[2] += gnd
filtered_left += c1[1]

# Low-Pass Filter for right channel
r2 = Part('Device', 'R', value='10k')
c2 = Part('Device', 'C', value='0.1uF')
filtered_right = Net('FILTERED_RIGHT')

bt_right += r2[1]
r2[2] += c2[1]
c2[2] += gnd
filtered_right += c2[1]

# High-Pass Filter for left channel
r3 = Part('Device', 'R', value='1k')
c3 = Part('Device', 'C', value='0.1uF')
hp_filtered_left = Net('HP_FILTERED_LEFT')

filtered_left += c3[1]
c3[2] += r3[1]
r3[2] += gnd
hp_filtered_left += r3[1]

# High-Pass Filter for right channel
r4 = Part('Device', 'R', value='1k')
c4 = Part('Device', 'C', value='0.1uF')
hp_filtered_right = Net('HP_FILTERED_RIGHT')

filtered_right += c4[1]
c4[2] += r4[1]
r4[2] += gnd
hp_filtered_right += r4[1]

# Op-Amp for amplification (e.g., TL072)
op_amp = Part('AnalogDevices', 'TL072', footprint='DIP-8')

op_amp['V+'] += vcc  # Ensure VCC is connected to the correct voltage level (5V from booster)
op_amp['V-'] += gnd

op_amp_left_out = Net('OP_AMP_LEFT_OUT')
op_amp_right_out = Net('OP_AMP_RIGHT_OUT')

hp_filtered_left += op_amp[3]  # Non-inverting input
op_amp_left_out += op_amp[1]  # Output

hp_filtered_right += op_amp[5]  # Non-inverting input
op_amp_right_out += op_amp[7]  # Output

# PAM8403 Amplifier
pam8403 = Part('Module', 'PAM8403', footprint='DIP-8')

pam8403['VCC'] += vcc
pam8403['GND'] += gnd
pam8403['INL'] += op_amp_left_out
pam8403['INR'] += op_amp_right_out

pam8403_out_left = Net('SPEAKER_LEFT')
pam8403_out_right = Net('SPEAKER_RIGHT')

pam8403_out_left += pam8403['OUTL']
pam8403_out_right += pam8403['OUTR']

# Microphone circuit
mic = Part('Device', 'Microphone')
mic_amp = Part('AnalogDevices', 'OpAmp', value='Mic Amplifier')

mic_out = Net('MIC_OUT')
mic['+'] += mic_out
mic['-'] += gnd

mic_amp['IN+'] += mic_out
mic_amp['IN-'] += gnd
mic_amp['OUT'] += bt_module['AUX']  # Connect to the Bluetooth module auxiliary input

# Switch for power control
switch = Part('Switch', 'SW_SPST')
switch['1'] += battery['+']
switch['2'] += booster['IN']

# Voltage regulator (AMS1117)
regulator = Part('Power_Management', 'AMS1117', value='3.3V')
regulator['IN'] += booster['OUT']
regulator['GND'] += gnd
regulator['OUT'] += bt_module['VCC']  # Provide stable 3.3V to JDY-23

# Generate the netlist
generate_netlist(my_netlist.net)
