<!-- ============ HEADER ============ -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:3B4A1E,50:556B2F,100:8A9A5B&height=200&section=header&text=Lucas%20Magaldi&fontSize=52&fontColor=F5F5DC&fontAlignY=36&desc=Computer%20Engineering%20%E2%80%A2%20AI%20%E2%80%A2%20IoT%20%E2%80%A2%20Full-Stack&descAlignY=58&descSize=18&animation=fadeIn" alt="Lucas Magaldi" />
</p>

<p align="center">
  <a href="https://github.com/Magaldi2">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=1200&color=8A9A5B&center=true&vCenter=true&width=560&lines=Hi!+I'm+Lucas+%F0%9F%91%8B;Computer+Engineering+student;Building+projects+with+ESP32+and+LoRa+%F0%9F%93%A1;Exploring+Artificial+Intelligence+%F0%9F%A4%96;From+hardware+to+deploy+%F0%9F%9A%80" alt="Typing SVG" />
  </a>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/lucas-magaldi-2a3988222/" target="_blank"><img src="https://img.shields.io/badge/LinkedIn-556B2F?style=for-the-badge&logo=linkedin&logoColor=F5F5DC" alt="LinkedIn" /></a>
  <a href="https://www.instagram.com/maga_019_lucas/" target="_blank"><img src="https://img.shields.io/badge/Instagram-556B2F?style=for-the-badge&logo=instagram&logoColor=F5F5DC" alt="Instagram" /></a>
  <img src="https://komarev.com/ghpvc/?username=Magaldi2&color=556B2F&style=for-the-badge&label=PROFILE+VIEWS" alt="Profile views" />
</p>

---

### 🌿 About me

<img align="right" height="130" src="assets/mascot.png" alt="" />

```ts
const lucas = {
  education: "Computer Engineering",
  focus:     ["IoT", "AI", "Full-Stack Development", "Embedded Systems"],
  hardware:  ["ESP32", "LoRa", "Microcontrollers", "Prototyping"],
  software:  ["JavaScript", "Python", "C/C++", "Java", "TypeScript", "Go"],
  learning:  "to connect sensors, AI models and web apps into a single system",
};
```

### 🧭 What I work on

<table>
  <tr>
    <td width="33%" valign="top">
      <h4>📡 IoT & Embedded Systems</h4>
      Hands-on projects with <b>ESP32</b>, <b>LoRa kits</b> and microcontrollers: from prototyping and sensor reading to long-range communication.
    </td>
    <td width="33%" valign="top">
      <h4>🤖 Artificial Intelligence</h4>
      <b>AI</b> applications with <b>Python</b>: experiments, automation and integrating models into real products.
    </td>
    <td width="33%" valign="top">
      <h4>🌐 Full-Stack</h4>
      APIs with <b>Spring</b>, <b>Laravel</b>, <b>Flask</b> and <b>Node.js</b>; interfaces with <b>React</b>, <b>Flutter</b> and <b>Electron</b>; data in <b>MySQL</b> and <b>PostgreSQL</b>.
    </td>
  </tr>
</table>

### 🧪 Featured project: MonitorTemp (undergraduate thesis)

<i>MonitorTemp: IoT system for continuous temperature and humidity monitoring in the transport of immunobiologicals</i> · PUC-Campinas, 2026

An IoT, SaaS-style system that keeps an eye on the **vaccine cold chain** (2–8 °C, ANVISA RDC 430/2020) for health centers, carriers and manufacturers. Battery-powered sensor nodes read temperature, humidity and lid opening, and send compact binary packets over **LoRa**. Alerts fire as soon as readings drift. Humidity is studied as a complementary **early-warning signal**, still being validated with data from the device itself.

```text
ESP32 sensor node      DS18B20 ×2 · DHT22 · lid switch
   │  LoRa 915 MHz · 24-byte binary packet · CRC-16
   ▼
Raspberry Pi gateway   GPS · Mosquitto · Node-RED · InfluxDB
   │  MQTT → HTTPS
   ▼
FastAPI cloud API      PostgreSQL · Redis · Docker on Azure
   │
   ▼
Web + Android app      Expo / React Native
```

<p align="left">
  <img src="https://img.shields.io/badge/ESP32-556B2F?style=for-the-badge&logo=espressif&logoColor=F5F5DC" alt="ESP32" />
  <img src="https://img.shields.io/badge/LoRa-556B2F?style=for-the-badge&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjRjVGNURDIiBzdHJva2Utd2lkdGg9IjIiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCI%2BPGNpcmNsZSBjeD0iMTIiIGN5PSIxMiIgcj0iMiIgZmlsbD0iI0Y1RjVEQyIvPjxwYXRoIGQ9Ik04LjUgOC41YTUgNSAwIDAgMCAwIDdNMTUuNSA4LjVhNSA1IDAgMCAxIDAgN001LjYgNS42YTkgOSAwIDAgMCAwIDEyLjhNMTguNCA1LjZhOSA5IDAgMCAxIDAgMTIuOCIvPjwvc3ZnPg%3D%3D&logoColor=F5F5DC" alt="LoRa" />
  <img src="https://img.shields.io/badge/Raspberry_Pi-556B2F?style=for-the-badge&logo=raspberrypi&logoColor=F5F5DC" alt="Raspberry Pi" />
  <img src="https://img.shields.io/badge/C%2B%2B-556B2F?style=for-the-badge&logo=cplusplus&logoColor=F5F5DC" alt="C++" />
  <img src="https://img.shields.io/badge/Python-556B2F?style=for-the-badge&logo=python&logoColor=F5F5DC" alt="Python" />
  <img src="https://img.shields.io/badge/FastAPI-556B2F?style=for-the-badge&logo=fastapi&logoColor=F5F5DC" alt="FastAPI" />
  <img src="https://img.shields.io/badge/PostgreSQL-556B2F?style=for-the-badge&logo=postgresql&logoColor=F5F5DC" alt="PostgreSQL" />
  <img src="https://img.shields.io/badge/Redis-556B2F?style=for-the-badge&logo=redis&logoColor=F5F5DC" alt="Redis" />
  <img src="https://img.shields.io/badge/MQTT-556B2F?style=for-the-badge&logo=mqtt&logoColor=F5F5DC" alt="MQTT" />
  <img src="https://img.shields.io/badge/Node--RED-556B2F?style=for-the-badge&logo=nodered&logoColor=F5F5DC" alt="Node-RED" />
  <img src="https://img.shields.io/badge/InfluxDB-556B2F?style=for-the-badge&logo=influxdb&logoColor=F5F5DC" alt="InfluxDB" />
  <img src="https://img.shields.io/badge/Expo-556B2F?style=for-the-badge&logo=expo&logoColor=F5F5DC" alt="Expo" />
  <img src="https://img.shields.io/badge/Docker-556B2F?style=for-the-badge&logo=docker&logoColor=F5F5DC" alt="Docker" />
  <img src="https://img.shields.io/badge/Azure-556B2F?style=for-the-badge&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0iI0Y1RjVEQyIgZD0iTTcgMTloMTAuNWE0LjUgNC41IDAgMCAwIC42LTguOTZBNiA2IDAgMCAwIDYuNCA5LjEgNSA1IDAgMCAwIDcgMTl6Ii8%2BPC9zdmc%2B&logoColor=F5F5DC" alt="Azure" />
</p>

<table>
  <tr>
    <td width="50%" align="center">
      <a href="assets/tcc/system-360-large.webp"><img src="assets/tcc/system-360.webp" width="100%" alt="Rotating 3D render of the MonitorTemp sensor box and gateway" /></a><br>
      <sub>Sensor box and LoRa gateway · click to enlarge</sub>
    </td>
    <td width="50%" align="center">
      <a href="assets/tcc/sensor-board-360-large.webp"><img src="assets/tcc/sensor-board-360.webp" width="100%" alt="Rotating 3D render of the ESP32 + LoRa sensor board" /></a><br>
      <sub>ESP32 + LoRa sensor board · click to enlarge</sub>
    </td>
  </tr>
</table>

<p align="center"><sub>🤖 The 3D models were AI-generated from real photos of the physical prototype.</sub></p>

<p align="center">
  <a href="assets/tcc/MonitorTemp-TCC-2026.pdf"><img src="https://img.shields.io/badge/Read_the_paper-PDF-556B2F?style=for-the-badge&logo=readthedocs&logoColor=F5F5DC&labelColor=3B4A1E" alt="Read the paper (PDF)" /></a><br>
  <sub>Full paper in Portuguese, with an English abstract.</sub>
</p>

<sub>🔒 The firmware, gateway, backend and app repositories are private while the thesis is in progress.</sub>

### 🛠️ Tech stack

<p align="left"><b>Languages</b><br>
  <img src="https://img.shields.io/badge/C-556B2F?style=for-the-badge&logo=c&logoColor=F5F5DC" alt="C" />
  <img src="https://img.shields.io/badge/C%2B%2B-556B2F?style=for-the-badge&logo=cplusplus&logoColor=F5F5DC" alt="C++" />
  <img src="https://img.shields.io/badge/Python-556B2F?style=for-the-badge&logo=python&logoColor=F5F5DC" alt="Python" />
  <img src="https://img.shields.io/badge/Java-556B2F?style=for-the-badge&logo=openjdk&logoColor=F5F5DC" alt="Java" />
  <img src="https://img.shields.io/badge/JavaScript-556B2F?style=for-the-badge&logo=javascript&logoColor=F5F5DC" alt="JavaScript" />
  <img src="https://img.shields.io/badge/TypeScript-556B2F?style=for-the-badge&logo=typescript&logoColor=F5F5DC" alt="TypeScript" />
  <img src="https://img.shields.io/badge/PHP-556B2F?style=for-the-badge&logo=php&logoColor=F5F5DC" alt="PHP" />
  <img src="https://img.shields.io/badge/Go-556B2F?style=for-the-badge&logo=go&logoColor=F5F5DC" alt="Go" />
  <img src="https://img.shields.io/badge/Dart-556B2F?style=for-the-badge&logo=dart&logoColor=F5F5DC" alt="Dart" />
  <img src="https://img.shields.io/badge/HTML5-556B2F?style=for-the-badge&logo=html5&logoColor=F5F5DC" alt="HTML5" />
  <img src="https://img.shields.io/badge/CSS-556B2F?style=for-the-badge&logo=css&logoColor=F5F5DC" alt="CSS" />
</p>

<p align="left"><b>Hardware & IoT</b><br>
  <img src="https://img.shields.io/badge/Arduino-556B2F?style=for-the-badge&logo=arduino&logoColor=F5F5DC" alt="Arduino" />
  <img src="https://img.shields.io/badge/Raspberry_Pi-556B2F?style=for-the-badge&logo=raspberrypi&logoColor=F5F5DC" alt="Raspberry Pi" />
  <img src="https://img.shields.io/badge/ESP32-556B2F?style=for-the-badge&logo=espressif&logoColor=F5F5DC" alt="ESP32" />
  <img src="https://img.shields.io/badge/LoRa-556B2F?style=for-the-badge&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjRjVGNURDIiBzdHJva2Utd2lkdGg9IjIiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCI%2BPGNpcmNsZSBjeD0iMTIiIGN5PSIxMiIgcj0iMiIgZmlsbD0iI0Y1RjVEQyIvPjxwYXRoIGQ9Ik04LjUgOC41YTUgNSAwIDAgMCAwIDdNMTUuNSA4LjVhNSA1IDAgMCAxIDAgN001LjYgNS42YTkgOSAwIDAgMCAwIDEyLjhNMTguNCA1LjZhOSA5IDAgMCAxIDAgMTIuOCIvPjwvc3ZnPg%3D%3D&logoColor=F5F5DC" alt="LoRa" />
  <img src="https://img.shields.io/badge/MQTT-556B2F?style=for-the-badge&logo=mqtt&logoColor=F5F5DC" alt="MQTT" />
  <img src="https://img.shields.io/badge/Node--RED-556B2F?style=for-the-badge&logo=nodered&logoColor=F5F5DC" alt="Node-RED" />
</p>

<p align="left"><b>Frameworks & Libraries</b><br>
  <img src="https://img.shields.io/badge/React-556B2F?style=for-the-badge&logo=react&logoColor=F5F5DC" alt="React" />
  <img src="https://img.shields.io/badge/Node.js-556B2F?style=for-the-badge&logo=nodedotjs&logoColor=F5F5DC" alt="Node.js" />
  <img src="https://img.shields.io/badge/Spring-556B2F?style=for-the-badge&logo=spring&logoColor=F5F5DC" alt="Spring" />
  <img src="https://img.shields.io/badge/Laravel-556B2F?style=for-the-badge&logo=laravel&logoColor=F5F5DC" alt="Laravel" />
  <img src="https://img.shields.io/badge/Flask-556B2F?style=for-the-badge&logo=flask&logoColor=F5F5DC" alt="Flask" />
  <img src="https://img.shields.io/badge/FastAPI-556B2F?style=for-the-badge&logo=fastapi&logoColor=F5F5DC" alt="FastAPI" />
  <img src="https://img.shields.io/badge/Flutter-556B2F?style=for-the-badge&logo=flutter&logoColor=F5F5DC" alt="Flutter" />
  <img src="https://img.shields.io/badge/Electron-556B2F?style=for-the-badge&logo=electron&logoColor=F5F5DC" alt="Electron" />
  <img src="https://img.shields.io/badge/Tailwind_CSS-556B2F?style=for-the-badge&logo=tailwindcss&logoColor=F5F5DC" alt="Tailwind CSS" />
  <img src="https://img.shields.io/badge/Expo-556B2F?style=for-the-badge&logo=expo&logoColor=F5F5DC" alt="Expo" />
</p>

<p align="left"><b>Data & Tools</b><br>
  <img src="https://img.shields.io/badge/MySQL-556B2F?style=for-the-badge&logo=mysql&logoColor=F5F5DC" alt="MySQL" />
  <img src="https://img.shields.io/badge/PostgreSQL-556B2F?style=for-the-badge&logo=postgresql&logoColor=F5F5DC" alt="PostgreSQL" />
  <img src="https://img.shields.io/badge/Redis-556B2F?style=for-the-badge&logo=redis&logoColor=F5F5DC" alt="Redis" />
  <img src="https://img.shields.io/badge/InfluxDB-556B2F?style=for-the-badge&logo=influxdb&logoColor=F5F5DC" alt="InfluxDB" />
  <img src="https://img.shields.io/badge/Docker-556B2F?style=for-the-badge&logo=docker&logoColor=F5F5DC" alt="Docker" />
  <img src="https://img.shields.io/badge/Azure-556B2F?style=for-the-badge&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI%2BPHBhdGggZmlsbD0iI0Y1RjVEQyIgZD0iTTcgMTloMTAuNWE0LjUgNC41IDAgMCAwIC42LTguOTZBNiA2IDAgMCAwIDYuNCA5LjEgNSA1IDAgMCAwIDcgMTl6Ii8%2BPC9zdmc%2B&logoColor=F5F5DC" alt="Azure" />
  <img src="https://img.shields.io/badge/Git-556B2F?style=for-the-badge&logo=git&logoColor=F5F5DC" alt="Git" />
  <img src="https://img.shields.io/badge/GitHub-556B2F?style=for-the-badge&logo=github&logoColor=F5F5DC" alt="GitHub" />
  <img src="https://img.shields.io/badge/Linux-556B2F?style=for-the-badge&logo=linux&logoColor=F5F5DC" alt="Linux" />
  <img src="https://img.shields.io/badge/VS_Code-556B2F?style=for-the-badge&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSIjRjVGNURDIiBzdHJva2Utd2lkdGg9IjIuMiIgc3Ryb2tlLWxpbmVjYXA9InJvdW5kIiBzdHJva2UtbGluZWpvaW49InJvdW5kIj48cGF0aCBkPSJNOCA3bC01IDUgNSA1TTE2IDdsNSA1LTUgNU0xNCA0bC00IDE2Ii8%2BPC9zdmc%2B&logoColor=F5F5DC" alt="VS Code" />
</p>

---

### 📊 GitHub metrics

<p align="center">
  <img height="170" src="https://github-readme-stats.vercel.app/api?username=Magaldi2&show_icons=true&include_all_commits=true&count_private=true&hide_border=false&bg_color=1B2110&title_color=A9BA6B&icon_color=8A9A5B&text_color=E8E8D0&border_color=556B2F&border_radius=10" alt="GitHub stats" />
  <img height="170" src="https://github-readme-stats.vercel.app/api/top-langs/?username=Magaldi2&layout=compact&langs_count=8&bg_color=1B2110&title_color=A9BA6B&text_color=E8E8D0&border_color=556B2F&border_radius=10" alt="Top languages" />
</p>

<p align="center">
  <img src="https://streak-stats.demolab.com?user=Magaldi2&background=1B2110&border=556B2F&ring=8A9A5B&fire=A9BA6B&currStreakNum=E8E8D0&sideNums=E8E8D0&currStreakLabel=A9BA6B&sideLabels=A9BA6B&dates=9AA27A&border_radius=10" alt="Contribution streak" />
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Magaldi2/Magaldi2/output/github-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Magaldi2/Magaldi2/output/github-snake.svg" />
    <img width="100%" alt="Contribution snake" src="https://raw.githubusercontent.com/Magaldi2/Magaldi2/output/github-snake-dark.svg" />
  </picture>
</p>

---

<p align="center">
  <i>"From sensor to server, one commit at a time."</i>
</p>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:8A9A5B,50:556B2F,100:3B4A1E&height=110&section=footer" width="100%" alt="" />
