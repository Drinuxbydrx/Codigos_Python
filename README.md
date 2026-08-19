# Codigos Python - Pentesting Web
Principalmente en este repositorio se busca poner en practica los fundamentos de programacion orientada a objetos junto con arquitectura limpia y patrones de diseño.Ya que este tipo de metodologia puede ser aplicada a cualquier entorno donde uno desee programar.
El area donde se eligio aplicar estos patrones es en el area de cyberseguridad por eso se realizaron diferente tipo de soluciones a los problemas propuestos por la plataforma portswingger en la seccion SQLI.
 

## 🚀 EvoluciOn y Contenido del Repositorio

### 📁 `Sqli_Union`

* **Ejercicio 1 — POO:**
  Implementacion inicial orientada a objetos. Enfocada en la resolucion funcional del laboratorio sin aplicar capas de separacion ni arquitectura limpia.
  
* **Ejercicio 2 — POO:**
  Mejora en el diseño POO. Se aplica una abstraccion basica del principio de Responsabilidad unica

* **Ejercicio 3 — Arquitectura Limpia y Patron Strategy :**
  Implementacion completa aplicando **Clean Architecture** y el patron de diseño **Strategy**. 

## 📦 Prerrequisitos e Instalacion

Cada ejercicio o script puede requerir librerias especificas de Python como requests o beautifulsoup4. Se recomienda encarecidamente utilizar un entorno virtual (venv) independiente para cada ejercicio para evitar conflictos de dependencias.

1. Clonar el repositorio
```bash
git clone https://github.com/tu-usuario/Codigos_Python.git
cd Codigos_Python
```
2. Configurar entorno virtual por ejercicio

cd Ejercicio1

En linux

```bash
python3 -m venv venv
source venv/bin/activate
```
En windows

```bash
python -m venv venv
venv\Scripts\activate.bat
```

3. Instalar librerias

Ejercicio 1 solo requiere
```bash
pip install requests
```
Ejercicio 2 y 3 solo requiere
```bash
pip install requests beautifulsoup4

pip install requests
```
