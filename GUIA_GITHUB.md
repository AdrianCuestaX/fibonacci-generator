# 🚀 Guía Completa: Publicar tu Proyecto en GitHub

Esta guía te llevará paso a paso desde la instalación de Git hasta la publicación de tu código en GitHub con manejo de ramas para trazabilidad.

---

## 📥 PASO 1: Instalar Git en Windows

### Opción A: Instalación Recomendada (Git for Windows)

1. **Descargar Git:**
   - Ve a: https://git-scm.com/download/win
   - Se descargará automáticamente la última versión (64-bit)

2. **Instalar Git:**
   - Ejecuta el instalador descargado
   - Acepta las opciones por defecto (solo haz clic en "Next")
   - **IMPORTANTE:** En la pantalla "Adjusting your PATH environment", selecciona:
     - ✅ "Git from the command line and also from 3rd-party software" (opción recomendada)
   - Continúa con "Next" hasta finalizar

3. **Verificar la instalación:**
   - Abre PowerShell o CMD
   - Ejecuta: `git --version`
   - Deberías ver algo como: `git version 2.51.0.windows.1`

### Opción B: Instalación con Interfaz Gráfica (TortoiseGit)

Si prefieres una interfaz gráfica:
- Descarga desde: https://tortoisegit.org/download/
- Instala primero Git for Windows (Paso A)
- Luego instala TortoiseGit

---

## ⚙️ PASO 2: Configurar Git (Primera vez)

Abre PowerShell en tu carpeta del proyecto y ejecuta:

```powershell
# Configurar tu nombre (aparecerá en los commits)
git config --global user.name "Tu Nombre"

# Configurar tu email (usa el mismo de GitHub)
git config --global user.email "tuemail@ejemplo.com"

# Verificar configuración
git config --list
```

---

## 🌐 PASO 3: Crear una Cuenta en GitHub (si no tienes)

1. Ve a: https://github.com
2. Haz clic en "Sign up"
3. Completa el registro con tu email
4. Verifica tu email

---

## 📦 PASO 4: Crear un Repositorio en GitHub

1. **En GitHub:**
   - Haz clic en el botón "+" (arriba derecha) → "New repository"
   - Nombre del repositorio: `fibonacci-generator` (o el que prefieras)
   - Descripción: "Generador de Serie de Fibonacci con interfaz gráfica en Python"
   - Selecciona: ⚪ Public (o 🔒 Private si lo prefieres privado)
   - ❌ NO marques "Add a README file" (ya tienes uno)
   - Haz clic en "Create repository"

2. **Copia la URL del repositorio:**
   - Verás algo como: `https://github.com/tu-usuario/fibonacci-generator.git`
   - Guárdala, la necesitarás

---

## 💻 PASO 5: Inicializar Git en tu Proyecto

Abre PowerShell en la carpeta de tu proyecto y ejecuta:

```powershell
# Inicializar repositorio Git
git init

# Verificar estado
git status
```

---

## 📝 PASO 6: Hacer tu Primer Commit

```powershell
# Agregar todos los archivos al staging area
git add .

# Crear el primer commit
git commit -m "Initial commit: Proyecto Fibonacci con interfaz gráfica"

# Verificar el commit
git log --oneline
```

---

## 🔗 PASO 7: Conectar con GitHub y Subir el Código

```powershell
# Renombrar la rama principal a 'main' (estándar de GitHub)
git branch -M main

# Conectar con tu repositorio de GitHub (reemplaza con tu URL)
git remote add origin https://github.com/TU-USUARIO/fibonacci-generator.git

# Subir el código a GitHub
git push -u origin main
```

**Nota:** Te pedirá autenticación. Usa tu usuario y contraseña de GitHub, o mejor aún, un Personal Access Token (ver sección de seguridad abajo).

---

## 🌿 PASO 8: Trabajar con Ramas para Trazabilidad

### Flujo de Trabajo Recomendado:

```powershell
# 1. Ver en qué rama estás
git branch

# 2. Crear una nueva rama para una nueva funcionalidad
git checkout -b feature/nueva-funcionalidad

# Ejemplo: Agregar validación de entrada
git checkout -b feature/validacion-mejorada

# 3. Hacer cambios en tu código...
# (edita tus archivos)

# 4. Ver qué archivos cambiaron
git status

# 5. Agregar los cambios
git add .

# 6. Hacer commit con mensaje descriptivo
git commit -m "feat: Mejorar validación de entrada de usuario"

# 7. Subir la rama a GitHub
git push origin feature/validacion-mejorada

# 8. Volver a la rama principal
git checkout main

# 9. Fusionar los cambios (merge)
git merge feature/validacion-mejorada

# 10. Subir los cambios a main
git push origin main
```

### Convención de Nombres de Ramas:

- `feature/nombre` - Para nuevas funcionalidades
- `bugfix/nombre` - Para corrección de errores
- `hotfix/nombre` - Para correcciones urgentes
- `docs/nombre` - Para documentación
- `refactor/nombre` - Para refactorización de código

### Ejemplos Prácticos:

```powershell
# Agregar nueva funcionalidad de exportar resultados
git checkout -b feature/exportar-resultados

# Corregir un bug en el cálculo
git checkout -b bugfix/correccion-calculo

# Mejorar la documentación
git checkout -b docs/actualizar-readme
```

---

## 📊 PASO 9: Comandos Útiles para el Día a Día

```powershell
# Ver estado actual
git status

# Ver historial de commits
git log --oneline --graph --all

# Ver diferencias antes de hacer commit
git diff

# Ver todas las ramas (locales y remotas)
git branch -a

# Eliminar una rama local (después de hacer merge)
git branch -d feature/nombre-rama

# Actualizar tu repositorio local con cambios de GitHub
git pull origin main

# Ver ramas remotas
git remote -v

# Deshacer cambios no guardados en un archivo
git checkout -- nombre-archivo.py

# Ver quién modificó cada línea de un archivo
git blame nombre-archivo.py
```

---

## 🔐 PASO 10: Autenticación con GitHub (Personal Access Token)

GitHub ya no acepta contraseñas para operaciones Git. Necesitas un token:

1. **Crear un Token:**
   - Ve a GitHub → Settings (tu perfil)
   - Developer settings → Personal access tokens → Tokens (classic)
   - "Generate new token" → "Generate new token (classic)"
   - Nombre: "Git Operations"
   - Selecciona: ✅ repo (todos los permisos de repositorio)
   - Genera el token y **CÓPIALO** (no lo verás de nuevo)

2. **Usar el Token:**
   - Cuando Git te pida contraseña, pega el token en lugar de tu contraseña
   - O configura el credential helper:
   ```powershell
   git config --global credential.helper wincred
   ```

---

## 🎯 PASO 11: Flujo de Trabajo Completo - Ejemplo Real

```powershell
# 1. Asegurarte de estar en main y actualizado
git checkout main
git pull origin main

# 2. Crear rama para nueva funcionalidad
git checkout -b feature/agregar-graficos

# 3. Hacer cambios en el código
# (editas tus archivos, agregas gráficos, etc.)

# 4. Ver qué cambió
git status
git diff

# 5. Agregar cambios
git add .

# 6. Hacer commit
git commit -m "feat: Agregar visualización gráfica de la serie"

# 7. Subir rama a GitHub
git push origin feature/agregar-graficos

# 8. Crear Pull Request en GitHub (opcional pero recomendado)
# - Ve a tu repositorio en GitHub
# - Verás un botón "Compare & pull request"
# - Agrega descripción y crea el PR
# - Revisa los cambios
# - Haz merge del PR

# 9. O hacer merge localmente
git checkout main
git merge feature/agregar-graficos
git push origin main

# 10. Limpiar rama antigua (opcional)
git branch -d feature/agregar-graficos
git push origin --delete feature/agregar-graficos
```

---

## 📋 Convención de Mensajes de Commit

Usa prefijos para claridad:

- `feat:` - Nueva funcionalidad
- `fix:` - Corrección de bug
- `docs:` - Cambios en documentación
- `style:` - Formato, espacios (no afecta código)
- `refactor:` - Refactorización de código
- `test:` - Agregar o modificar tests
- `chore:` - Tareas de mantenimiento

**Ejemplos:**
```
feat: Agregar botón de exportar a CSV
fix: Corregir cálculo de Fibonacci para n=0
docs: Actualizar README con instrucciones de instalación
refactor: Separar lógica de GUI en componentes
```

---

## 🆘 Solución de Problemas Comunes

### Error: "git no se reconoce como comando"
**Solución:** Reinicia PowerShell después de instalar Git, o reinicia tu computadora.

### Error: "Permission denied (publickey)"
**Solución:** Usa HTTPS en lugar de SSH, o configura SSH keys.

### Error: "Updates were rejected"
**Solución:** 
```powershell
git pull origin main --rebase
git push origin main
```

### Deshacer el último commit (sin perder cambios)
```powershell
git reset --soft HEAD~1
```

### Deshacer el último commit (perdiendo cambios)
```powershell
git reset --hard HEAD~1
```

---

## 🎓 Recursos Adicionales

- **Documentación oficial de Git:** https://git-scm.com/doc
- **GitHub Guides:** https://guides.github.com
- **Git Cheat Sheet:** https://education.github.com/git-cheat-sheet-education.pdf
- **Visualizador de Git:** https://git-school.github.io/visualizing-git/

---

## ✅ Checklist Final

- [ ] Git instalado y configurado
- [ ] Cuenta de GitHub creada
- [ ] Repositorio creado en GitHub
- [ ] Código subido a GitHub
- [ ] Primera rama creada y fusionada
- [ ] .gitignore configurado
- [ ] README.md actualizado

---

## 💡 Consejos Finales

1. **Haz commits frecuentes** con mensajes descriptivos
2. **Usa ramas** para cada nueva funcionalidad o corrección
3. **Sincroniza regularmente** con `git pull` antes de empezar a trabajar
4. **Revisa los cambios** con `git diff` antes de hacer commit
5. **No subas archivos sensibles** (contraseñas, tokens, etc.)
6. **Documenta bien** tu código y mantén el README actualizado

---

¡Listo! Ahora tienes todo lo necesario para trabajar profesionalmente con Git y GitHub. 🚀
