    Z1 <- Z1 + 1
[A] IF X2 != 0 GOTO B
    IF Z1 != 0 GOTO E
[B] IF X1 != 0 GOTO C
    IF Z1 != 0 GOTO D
[C] X1 <- X1 - 1
    Y <- Y + 1
    Z2 <- Z2 + 1
    IF X1 != 0 GOTO C
[D] IF Z2 != 0 GOTO F
    IF Z1 != 0 GOTO G
[F] Z2 <- Z2 - 1
    X1 <- X1 + 1
    IF Z2 != 0 GOTO F
[G] X2 <- X2 - 1
    IF Z1 != 0 GOTO A
