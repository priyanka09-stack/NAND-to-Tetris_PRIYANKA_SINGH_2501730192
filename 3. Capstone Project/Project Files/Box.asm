// Check whether a key is pressed
(START)
    @KBD
    D=M
    @FILL
    D;JGT

    @CLEAR
    0;JMP

// Draw the black box
(FILL)
    @19328
    D=A
    @addr
    M=D

    @20
    D=A
    @count
    M=D

(FILLLOOP)
    @addr
    A=M
    M=-1

    @32
    D=A
    @addr
    M=D+M

    @count
    M=M-1
    D=M

    @FILLLOOP
    D;JGT

    @START
    0;JMP

// Erase the box
(CLEAR)
    @19328
    D=A
    @addr
    M=D

    @20
    D=A
    @count
    M=D

(CLEARLOOP)
    @addr
    A=M
    M=0

    @32
    D=A
    @addr
    M=D+M

    @count
    M=M-1
    D=M

    @CLEARLOOP
    D;JGT

    @START
    0;JMP
