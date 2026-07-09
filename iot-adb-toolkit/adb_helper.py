import subprocess
import time
from config import LOG_SAVE_PATH, FILTER_KEYWORDS

class AdbTool:
    def __init__(self):
        self.log_file = open(LOG_SAVE_PATH, "a", encoding="utf-8")

    def run_cmd(self, cmd):
        """执行adb命令，返回输出"""
        res = subprocess.check_output(cmd, shell=True, encoding="utf-8", errors="ignore")
        return res

    def get_device_version(self):
        """获取固件版本"""
        print("===== 设备固件信息 =====")
        ver = self.run_cmd("adb shell getprop ro.build.display.id")
        print("固件版本：", ver.strip())
        self.log_write(f"固件版本: {ver.strip()}")

    def monitor_log(self):
        """持续抓取并过滤关键日志"""
        print("开始实时抓取设备日志，Ctrl+C退出")
        proc = subprocess.Popen("adb logcat", shell=True, stdout=subprocess.PIPE, encoding="utf-8")
        while True:
            line = proc.stdout.readline()
            if not line:
                continue
            # 过滤关键字
            for key in FILTER_KEYWORDS:
                if key.lower() in line.lower():
                    print(line.strip())
                    self.log_write(line.strip())
                    break

    def reboot_device(self):
        """重启设备"""
        print("执行设备重启...")
        self.run_cmd("adb reboot")
        self.log_write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} 执行设备重启")

    def log_write(self, text):
        self.log_file.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} | {text}\n")
        self.log_file.flush()

    def close(self):
        self.log_file.close()

if __name__ == "__main__":
    tool = AdbTool()
    try:
        print("1.查看固件版本  2.实时日志监控  3.重启设备")
        choice = input("请输入数字选择功能：")
        if choice == "1":
            tool.get_device_version()
        elif choice == "2":
            tool.monitor_log()
        elif choice == "3":
            tool.reboot_device()
    except KeyboardInterrupt:
        print("\n程序退出")
        tool.close()
