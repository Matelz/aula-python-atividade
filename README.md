# Implemente uma classe ContaBancaria com os seguintes requisitos:

## 1. MODIFICADORES DE ACESSO
- titular (público)        → acessível de qualquer lugar
- __saldo   (privado)      → name mangling, não acessível diretamente

## 2. GETTERS e SETTERS
- get saldo                → retorna o saldo atual
- set saldo                → valida antes de atribuir

## 3. MAGIC FUNCTION
- __str__                  → representação legível da conta

## 4. MÉTODOS
- depositar(valor)         → adiciona valor ao saldo
- sacar(valor)             → subtrai valor, se houver saldo suficiente