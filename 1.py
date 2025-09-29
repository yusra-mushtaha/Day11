import pyautogui
import time
import subprocess
print(pyautogui.size())

pyautogui.position()
pyautogui.moveTo(1166, 1055, duration=1)
pyautogui.click()
pyautogui.moveTo(170, 62, duration=1)
pyautogui.click()
pyautogui.write('www.yu.edu.jo', interval=0.1)
pyautogui.press('enter')
pyautogui.moveTo(952, 155, duration=2)
pyautogui.press('enter')
pyautogui.scroll(-1400)
time.sleep(0.5)
pyautogui.moveTo(695, 330, duration=2)
pyautogui.press('enter')
pyautogui.hotkey('ctrl', 'a')
pyautogui.hotkey('ctrl', 'c')
time.sleep(2)
subprocess.Popen('notepad.exe')
time.sleep(2)
pyautogui.hotkey('ctrl', 'v')

