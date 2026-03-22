# 🧪 Selenium WebDriver + Python — Proyecto de Automatización

Proyecto completo de automatización de pruebas web con **Selenium 4**, **pytest** y el patrón **Page Object Model (POM)**.

---

## 📁 Estructura del Proyecto

```
selenium_project/
├── tests/
│   ├── test_login.py        # Pruebas de autenticación
│   ├── test_navigation.py   # Navegación y elementos dinámicos
│   └── test_advanced.py     # Alertas, frames, ventanas, cookies, JS
├── pages/
│   ├── base_page.py         # Clase base con métodos reutilizables
│   ├── login_page.py        # POM — Página de Login
│   ├── home_page.py         # POM — Página Principal
│   ├── dynamic_page.py      # POM — Elementos Dinámicos
│   └── alerts_page.py       # POM — Alertas, Frames, Ventanas
├── utils/
│   ├── driver_factory.py    # Fábrica de WebDrivers (Chrome/Firefox/Edge)
│   └── wait_helper.py       # Esperas explícitas centralizadas
├── reports/                 # Reportes generados automáticamente
├── screenshots/             # Capturas en caso de fallo
├── conftest.py              # Fixtures y hooks de pytest
├── pytest.ini               # Configuración de pytest
└── requirements.txt         # Dependencias del proyecto
```

---

## ⚙️ Instalación

### 1. Clonar / descomprimir el proyecto

```bash
cd selenium_project
```

### 2. Crear entorno virtual

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

> Los drivers de navegador se descargan automáticamente con `webdriver-manager`.

---

## 🚀 Ejecución de Pruebas

### Todos los tests (Chrome por defecto)

```bash
pytest tests/ -v
```

### Seleccionar navegador

```bash
pytest tests/ --browser=firefox -v
pytest tests/ --browser=edge    -v
pytest tests/ --browser=chrome  -v
```

### Modo headless (sin ventana gráfica — ideal para CI/CD)

```bash
pytest tests/ --headless -v
```

### Ejecutar por marcador

```bash
pytest tests/ -m smoke      -v   # Solo pruebas críticas
pytest tests/ -m regression -v   # Suite completa
pytest tests/ -m login      -v   # Solo login
pytest tests/ -m advanced   -v   # Avanzadas
```

### Ejecutar en paralelo (requiere pytest-xdist)

```bash
pytest tests/ -n 4 -v   # 4 procesos paralelos
```

### Con reporte HTML

```bash
pytest tests/ -v
# Abre reports/report.html en el navegador
```

### Con reporte Allure

```bash
pytest tests/ --alluredir=reports/allure-results
allure serve reports/allure-results
```

---

## 🧩 Sitios de Práctica Utilizados

| Sitio | Qué se practica |
|---|---|
| `practicetestautomation.com/practice-test-login/` | Login, credenciales, POM |
| `the-internet.herokuapp.com/` | Navegación, links, estructura |
| `the-internet.herokuapp.com/dynamic_loading/1` | Esperas explícitas, elementos dinámicos |
| `the-internet.herokuapp.com/javascript_alerts` | Alertas JS (alert, confirm, prompt) |
| `the-internet.herokuapp.com/iframe` | iFrames |
| `the-internet.herokuapp.com/windows` | Múltiples ventanas |

---

## 📐 Patrón Page Object Model (POM)

```
Test                         Page Object              WebDriver
──────────────────────────────────────────────────────────────
test_successful_login()  →   LoginPage.login()    →   find_element()
                         →   LoginPage.is_logged_in() → find_element()
```

Cada página del sitio tiene su propia clase en `pages/`. Los localizadores
y las acciones están encapsulados allí. Los tests solo llaman métodos de negocio.

---

## 🛡️ Credenciales de Prueba (practicetestautomation.com)

```
Usuario válido   : student
Contraseña válida: Password123
```

---

## 📸 Capturas Automáticas en Fallos

Cuando un test falla, `conftest.py` captura automáticamente una captura de
pantalla y la guarda en `screenshots/FAIL_<nombre_test>.png`.

Si Allure está instalado, también se adjunta al reporte.

---

## 🔧 Agregar Nuevas Páginas

1. Crear `pages/nueva_pagina.py` heredando de `BasePage`
2. Definir localizadores como constantes de clase (tuplas `By.*`)
3. Implementar métodos de acción y verificación
4. Crear `tests/test_nueva_pagina.py` usando la fixture `driver`
