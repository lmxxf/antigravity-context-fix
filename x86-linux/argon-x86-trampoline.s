.text
.global _start
_start:
 mov 8(%rdx),%rsi
 test %rsi,%rsi
 jz done
 mov 64(%rsi),%esi
 cmp $1427,%esi
 je matched
 cmp $1437,%esi
 je matched
 cmp $1438,%esi
 je matched
 cmp $1532,%esi
 je matched
 cmp $1533,%esi
 je matched
 cmp $1534,%esi
 je matched
 cmp $1535,%esi
 je matched
 cmp $1525,%esi
 je matched
 cmp $1526,%esi
 je matched
 cmp $1527,%esi
 je matched
 cmp $1528,%esi
 je matched
 jmp done
matched:
 test %rax,%rax
 jz done
 movl $786432,12(%rax)
done:
 mov %rax,16(%rdx)
 mov %rdx,%rax
 jmp 0xa2c74db
