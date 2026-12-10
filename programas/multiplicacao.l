# Y = X1 * X2. Consome X1 e restaura X2 após cada soma.
# Z1 permite desvios; Z2 guarda temporariamente as unidades de X2.
Z1 <- Z1 + 1
[A] IF X1 != 0 GOTO B
IF Z1 != 0 GOTO E
[B] X1 <- X1 - 1
[C] IF X2 != 0 GOTO D
IF Z1 != 0 GOTO F
[D] X2 <- X2 - 1
Y <- Y + 1
Z2 <- Z2 + 1
IF Z1 != 0 GOTO C
[F] IF Z2 != 0 GOTO G
IF Z1 != 0 GOTO A
[G] Z2 <- Z2 - 1
X2 <- X2 + 1
IF Z1 != 0 GOTO F
