# Features/Recomendador.feature
Feature: Generador de Recomendaciones de Productos
  Como usuario del sistema
  Quiero recibir la recomendación del producto más barato
  Para ahorrar dinero en mis compras

  Scenario: Obtener recomendación usando simulación (Con Mocks)
    Given que el servicio externo tiene los productos "Laptop:1200,Mouse:25,Teclado:45"
    When solicito la recomendación del producto más barato
    Then el producto recomendado debe ser "Mouse" con un precio de 25.0

  Scenario: Obtener recomendación desde la API real (Sin Mocks)
    Given que tengo acceso a la API real de productos en internet
    When solicito la recomendación del producto más barato del catálogo real
    Then el sistema debe retornar un producto válido con nombre y precio mayor a cero