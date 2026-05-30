#!/bin/bash

for i in {23..37}; do
    mkdir -p test$i
done

# Test23
cat > test23/caller.f90 << 'EOF'
PROGRAM TEST
CHARACTER(10) :: X
CALL SOLVE(X)
END PROGRAM
EOF

cat > test23/callee.f90 << 'EOF'
SUBROUTINE SOLVE(X)
INTEGER :: X
END SUBROUTINE
EOF

# Test24
cat > test24/caller.f90 << 'EOF'
PROGRAM TEST
LOGICAL :: X
CALL SOLVE(X)
END PROGRAM
EOF

cat > test24/callee.f90 << 'EOF'
SUBROUTINE SOLVE(X)
INTEGER :: X
END SUBROUTINE
EOF

# Test25
cat > test25/caller.f90 << 'EOF'
PROGRAM TEST
REAL :: X
CALL SOLVE(X)
END PROGRAM
EOF

cat > test25/callee.f90 << 'EOF'
SUBROUTINE SOLVE(X)
CHARACTER(10) :: X
END SUBROUTINE
EOF

# Test26
cat > test26/caller.f90 << 'EOF'
PROGRAM TEST
INTEGER(8) :: N
CALL SOLVE(N)
END PROGRAM
EOF

cat > test26/callee.f90 << 'EOF'
SUBROUTINE SOLVE(N)
INTEGER(4) :: N
END SUBROUTINE
EOF

# Test27
cat > test27/caller.f90 << 'EOF'
PROGRAM TEST
REAL(16) :: X
CALL SOLVE(X)
END PROGRAM
EOF

cat > test27/callee.f90 << 'EOF'
SUBROUTINE SOLVE(X)
REAL(8) :: X
END SUBROUTINE
EOF

# Test28
cat > test28/caller.f90 << 'EOF'
PROGRAM TEST
REAL :: X
CALL UNKNOWN(X)
END PROGRAM
EOF

cat > test28/callee.f90 << 'EOF'
SUBROUTINE SOLVE(X)
REAL :: X
END SUBROUTINE
EOF

# Test29
cat > test29/caller.f90 << 'EOF'
PROGRAM TEST
INTEGER :: X
CALL SOLVE(X)
END PROGRAM
EOF

cat > test29/callee.f90 << 'EOF'
SUBROUTINE SOLVE(X,N)
REAL(8) :: X
INTEGER :: N
END SUBROUTINE
EOF

# Test30
cat > test30/caller.f90 << 'EOF'
PROGRAM TEST
REAL :: X
CALL SOLVE(X)
END PROGRAM
EOF

cat > test30/callee.f90 << 'EOF'
SUBROUTINE SOLVE(X,Y,Z)
REAL :: X
REAL :: Y
REAL :: Z
END SUBROUTINE
EOF

echo "Extra tests created successfully."
