# Y = X1 + X2. Consome as entradas; Z1 mantém o valor 1.
Z1 <- Z1 + 1
IF X1 != 0 GOTO A
IF Z1 != 0 GOTO C
[A] Y <- Y + 1
X1 <- X1 - 1
IF X1 != 0 GOTO A
[C] IF X2 != 0 GOTO B
IF Z1 != 0 GOTO E
[B] Y <- Y + 1
X2 <- X2 - 1
IF X2 != 0 GOTO B
