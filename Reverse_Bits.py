class Solution:
    def reverseBits(self, n: int) -> int:
         # 1) n'in bitlerine sağdan sola tek tek bakıp string'e ekliyoruz, böylece string kendiliğinden ters çıkıyor
        binary = ""
        for i in range(32):
            if n & (1 << i):
                binary += "1"
            else:
                binary += "0"

        # 2) String'i [::-1] ile çeviriyoruz ki index 0 en sağdaki basamağa (1'lik basamağa) denk gelsin
        res = 0
        for i, bit in enumerate(binary[::-1]):
           # 3) Karakter "1" ise res'in o basamağını |= ile 1 yapıyoruz, yani string'i tekrar sayıya çeviriyoruz
            if bit == "1":
                res |= (1 << i)

        return res

    