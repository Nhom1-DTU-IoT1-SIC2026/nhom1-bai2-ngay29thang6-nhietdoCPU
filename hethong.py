import matplotlib
matplotlib.use('TkAgg') # Hai dòng này ép máy phải bật cửa sổ hiển thị đồ thị

from gpiozero import CPUTemperature, LED
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import time

# Khởi tạo phần cứng
led_red = LED(17)
led_green = LED(27)
cpu = CPUTemperature()

# Dữ liệu cho đồ thị
x_data = []
y_data = []
max_points = 60 
current_state = None 

# Khởi tạo đồ thị
fig, ax = plt.subplots()

def update_graph(frame):
    global current_state
    
    # Đọc nhiệt độ CPU
    temp = cpu.temperature
    
    # Xử lý logic LED
    if temp > 60:
        if current_state != 'high':
            led_green.off()
            led_red.blink(on_time=0.5, off_time=0.5)
            current_state = 'high'
    else:
        if current_state != 'low':
            led_red.off()
            led_green.blink(on_time=0.5, off_time=0.5)
            current_state = 'low'
            
    # Cập nhật dữ liệu đồ thị
    current_time = time.strftime('%H:%M:%S')
    x_data.append(current_time)
    y_data.append(temp)
    
    if len(x_data) > max_points:
        x_data.pop(0)
        y_data.pop(0)
        
    # Vẽ lại đồ thị
    ax.clear()
    ax.plot(x_data, y_data, label=f"Nhiệt độ hiện tại: {temp:.1f}°C", color='blue')
    ax.axhline(y=60, color='red', linestyle='--', label="Ngưỡng 60°C")
    
    # Định dạng đồ thị
    ax.set_ylim(30, 85)
    ax.set_ylabel("Nhiệt độ (°C)")
    ax.set_title("Giám sát nhiệt độ CPU Raspberry Pi")
    ax.legend(loc="upper left")
    
    plt.xticks(rotation=45, ha='right')
    ax.set_xticks(ax.get_xticks()[::10])
    plt.tight_layout()

ani = animation.FuncAnimation(fig, update_graph, interval=1000, cache_frame_data=False)

if __name__ == "__main__":
    try:
        plt.show()
    except KeyboardInterrupt:
        led_red.off()
        led_green.off()
