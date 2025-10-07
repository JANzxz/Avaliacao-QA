# Autor

João Vitor Pereira Soares

# Gerenciador de Plantas

Um gerenciador de plantas pra um jardim, onde você pode controlar a quantidade de água e o estado de cada planta.

---

## O que posso fazer nesse Projeto?

Aqui você pode:

- Ver o que suas plantas tem a dizer.
- Regar plantas com uma quantidade específica de água.
- Consultar o status de cada planta:
  - **seca**
  - **saudável**
  - **encharcada**

---

## Regras do Negócio

1. Cada planta possui:
   - Nome
   - Quantidade de água acumulada
   - Status atual
2. O status da planta depende da água acumulada:
   - Menos de 50ml → `"seca"`
   - Entre 50ml e 200ml → `"saudável"`
   - Mais de 200ml → `"encharcada"`
3. Não é permitido regar uma planta com quantidade negativa.
4. Não é permitido adicionar duas plantas com o mesmo nome.
5. Consultar ou regar uma planta inexistente gera um erro.

---

## Arquivos importantes

### `Main.py`
e o arquivo principal que executa o gerenciamento de plantas.  
Ele cria plantas, rega e mostra o status de cada uma.

### `Prova.py`
Contém as classes:

- **Planta** → representa cada planta individual, com nome, água e status.  
- **GerenciadorPlantas** → gerencia várias plantas, permitindo adicioná-las, regá-las e consultar seu status.

### `Test_prova.py`
Contém testes automatizados utilizando **pytest**, garantindo que todas as funcionalidades funcionam corretamente:

- Testa a adição de plantas.
- Testa o método de regar plantas com diferentes quantidades.
- Testa comportamento ao consultar ou regar plantas inexistentes.
- Testa erros ao tentar regar com valores negativos ou adicionar plantas duplicadas.

---

## E para testar?

E facil, basta usar o comando pytest Test_prova.py.

## Prints

![alt text](image.png)

![alt text](image-1.png)