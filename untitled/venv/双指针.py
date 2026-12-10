class Solution:
    def merge(self , A, m, B, n):
        a = m -1
        b = n-1
        for i in range(m+n-1,-1,-1):
            if b < 0 or (a>=0 and A[a] >= B[b]):
                A[i] = A[a]
                a -= 1
            else:
                A[i] = B[b]
                b -= 1
        return A