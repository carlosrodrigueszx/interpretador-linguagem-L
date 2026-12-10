# Terceiro programa externo: Y = X1 + 1. Consome X1.
IF X1 != 0 GOTO A
Y <- Y + 1
IF Y != 0 GOTO E
[A] Y <- Y + 1
X1 <- X1 - 1
IF X1 != 0 GOTO A
Y <- Y + 1
