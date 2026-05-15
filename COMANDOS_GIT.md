# Guía de commits para subir el proyecto a GitHub

## Nombre recomendado del repositorio

```text
GA1-220501096-01-AA1-EV05_excepciones_python
```

## 1. Entrar a la carpeta del proyecto

```bash
cd GA1-220501096-01-AA1-EV05_excepciones
```

## 2. Inicializar Git

```bash
git init
```

## 3. Primer commit: estructura base

```bash
git add .gitignore README.md
git commit -m "Crear estructura inicial del proyecto"
```

## 4. Segundo commit: ejemplos de manejo de excepciones

```bash
git add ejemplos/
git commit -m "Agregar ejemplos de manejo de excepciones"
```

## 5. Tercer commit: reto práctico

```bash
git add reto/dividir_numeros.py
git commit -m "Implementar reto dividir numeros con excepciones"
```

## 6. Cuarto commit: documentación final

```bash
git add README.md COMANDOS_GIT.md
git commit -m "Documentar actividad y guia de ejecucion"
```

## 7. Conectar con GitHub

Primero crea el repositorio en GitHub con este nombre:

```text
GA1-220501096-01-AA1-EV05_excepciones_python
```

Luego copia la URL del repositorio y ejecuta:

```bash
git branch -M main
git remote add origin URL_DEL_REPOSITORIO
git push -u origin main
```

Ejemplo:

```bash
git remote add origin https://github.com/usuario/GA1-220501096-01-AA1-EV05_excepciones_python.git
git push -u origin main
```

## Verificar estado

```bash
git status
```
