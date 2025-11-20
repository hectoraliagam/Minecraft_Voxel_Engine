# Minecraft Voxel Engine

Este proyecto es un **motor voxel estilo Minecraft**, programado desde cero utilizando **Python**, **OpenGL**, **OpenSimplex Noise**, **Numba**, y una arquitectura modular orientada al rendimiento.  
Mi objetivo fue entender a profundidad cómo funcionan los motores voxel, la renderización de miles de bloques, el frustum culling, la generación procedural de terreno y la optimización con buffers empacados.

Este proyecto fue desarrollado como parte de mi aprendizaje autodidacta, tomando inspiración de repositorios open‑source y tutoriales de YouTube relacionados con motores voxel, gráficos 3D y arquitectura de juegos.

---

## 🚀 Características Principales

- **Mundo voxel completamente procedural**
- **Generación de terreno con OpenSimplex Noise**
- **Chunks optimizados (occlusion culling, greedy meshing parcial, frustum culling)**
- **Sistema de nubes volumétricas**
- **Agua con shader independiente**
- **Interacción con voxels (colocar/quitar)**
- **Sistema de selección del voxel enfocado**
- Renderizado eficiente usando:
  - VBOs empacados
  - Numba JIT
  - Vertex array objects (VAO)

---

## 🛠️ Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/hectoraliagam/voxel-engine
cd voxel-engine
```

### 2. Crear entorno virtual (recomendado)

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate   # Windows
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Ejecutar el juego

```bash
python main.py
```

---

## ⚙️ Configuración

En el archivo `app/settings.py` puedes modificar:

- **Resolución de la ventana**
- **Distancia de renderizado**
- **Tamaño del mundo**
- **SEED del terreno**
- **Altura del agua y nubes**
- **Tamaño de los chunks**

Ejemplo:

```python
SEED = 12345
CHUNK_SIZE = 32
RENDER_DISTANCE = 8
```

---

## 📸 Screenshots

![Terrain](screenshots/terrain.png)
![Clouds](screenshots/clouds.png)
![Caves](screenshots/caves.png)
![Voxel Interaction Build](screenshots/voxel_interaction_build.png)
![Voxel Interaction Destroy](screenshots/voxel_interaction_destroy.png)

---

## 📂 Estructura del Proyecto

```
├── app/
│   ├── meshes/
│   │   ├── base_mesh.py
│   │   ├── chunk_mesh_builder.py
│   │   ├── chunk_mesh.py
│   │   ├── cloud_mesh.py
│   │   ├── cube_mesh.py
│   │   └── quad_mesh.py
│   │
│   ├── world_objects/
│   │   ├── chunk.py
│   │   ├── clouds.py
│   │   ├── water.py
│   │   └── voxel_marker.py
│   │
│   ├── camera.py
│   ├── frustum.py
│   ├── noise.py
│   ├── player.py
│   ├── scene.py
│   ├── settings.py
│   ├── shader_program.py
│   ├── terrain_gen.py
│   ├── textures.py
│   ├── voxel_handler.py
│   └── world.py
│
├── assets/
│   ├── frame.png
│   ├── tex_array_0.png
│   └── water.png
│
├── shaders/
│   ├── fragments/
│   │   ├── chunk.frag
│   │   ├── clouds.frag
│   │   ├── quad.frag
│   │   ├── voxel_marker.frag
│   │   └── water.frag
│   │
│   └── vertexes/
│       ├── chunk.vert
│       ├── clouds.vert
│       ├── quad.vert
│       ├── voxel_marker.vert
│       └── water.vert
│
└── main.py
```

Cada módulo tiene su propia documentación interna con docstrings en español.

---

## 🙏 Créditos y Agradecimientos

Este proyecto fue creado como parte de mi camino de aprendizaje en gráficos 3D, optimización y motores de videojuegos.

Agradezco especialmente a:

- Autores de tutoriales en YouTube sobre motores voxel.
- Proyectos open‑source de los cuales tomé inspiración para arquitectura y optimización.
- Comunidad de Python, OpenGL y gráficos 3D.

Este motor es el resultado de estudiar, combinar ideas y escribir todo desde cero para entender cómo funciona realmente un mundo hecho de cubos.

---

## 📄 Licencia

Personal / Estudiantil – puedes usarlo para aprender, pero no para vender sin autorización.

---

## 📬 Contacto

**Hector Aliaga**  
🔗 GitHub: https://github.com/hectoraliagam  
✉️ Email:  aliagamdnhectorgbl@gmail.com 
