Z1 <- Z1 + 1
[A1] IF X1 != 0 GOTO A2
IF Z1 != 0 GOTO B1
[A2] X1 <- X1 - 1
Y <- Y + 1
IF X1 != 0 GOTO A2
[B1] IF X2 != 0 GOTO B2
IF Z1 != 0 GOTO E
[B2] X2 <- X2 - 1
Y <- Y + 1
IF X2 != 0 GOTO B2
IF Z1 != 0 GOTO B1
