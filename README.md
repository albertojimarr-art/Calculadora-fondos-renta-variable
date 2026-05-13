# Calculadora de Rendimiento - Renta Variable

Calculadora para fondos de inversión de renta variable.

## Metodología

- Base anual: 360 días
- Rendimiento del periodo
- Rendimiento anualizado compuesto

## Fórmulas

### Rendimiento del periodo

((Precio final + Distribuciones) / Precio inicial) - 1

### Rendimiento anualizado compuesto

(1 + Rendimiento periodo) ^ (360 / días) - 1

## Ejecutar localmente

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Ejecutar la app:

```bash
streamlit run app.py
```

## Archivos incluidos

- app.py
- requirements.txt
- README.md
- .gitignore
