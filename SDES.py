class SDES:

    key = [1,0,1,0,0,0,0,0,1,0]
    key1 = [0]*8
    key2 = [0]*8

    P10 = [3,5,2,7,4,10,1,9,8,6]
    P8 = [6,3,7,4,8,5,10,9]

    IP = [2,6,3,1,4,8,5,7]
    EP = [4,1,2,3,2,3,4,1]
    P4 = [2,4,3,1]
    IP_inv = [4,1,3,5,7,2,8,6]

    S0 = [
        [1,0,3,2],
        [3,2,1,0],
        [0,2,1,3],
        [3,1,3,2]
    ]

    S1 = [
        [0,1,2,3],
        [2,0,1,3],
        [3,0,1,0],
        [2,1,0,3]
    ]

    def shift(self, ar, n):
        while n > 0:
            temp = ar[0]
            for i in range(len(ar)-1):
                ar[i] = ar[i+1]
            ar[len(ar)-1] = temp
            n -= 1
        return ar


    def swap(self, array, n):
        l = []
        r = []

        for i in range(n):
            l.append(array[i])
            r.append(array[i+n])

        output = []
        for i in range(n):
            output.append(r[i])
        for i in range(n):
            output.append(l[i])

        return output


    def binary(self, val):
        if val == 0:
            return "00"
        elif val == 1:
            return "01"
        elif val == 2:
            return "10"
        else:
            return "11"


    def core_function(self, ar, key_):

        l = []
        r = []

        for i in range(4):
            l.append(ar[i])
            r.append(ar[i+4])

        ep = []
        for i in range(8):
            ep.append(r[self.EP[i]-1])

        for i in range(8):
            ar[i] = key_[i] ^ ep[i]

        l_1 = []
        r_1 = []

        for i in range(4):
            l_1.append(ar[i])
            r_1.append(ar[i+4])

        row = int(str(l_1[0]) + str(l_1[3]), 2)
        col = int(str(l_1[1]) + str(l_1[2]), 2)
        val = self.S0[row][col]
        str_l = self.binary(val)

        row = int(str(r_1[0]) + str(r_1[3]), 2)
        col = int(str(r_1[1]) + str(r_1[2]), 2)
        val = self.S1[row][col]
        str_r = self.binary(val)

        r_ = []
        for i in range(2):
            r_.append(int(str_l[i]))
        for i in range(2):
            r_.append(int(str_r[i]))

        r_p4 = []
        for i in range(4):
            r_p4.append(r_[self.P4[i]-1])

        for i in range(4):
            l[i] = l[i] ^ r_p4[i]

        output = []
        for i in range(4):
            output.append(l[i])
        for i in range(4):
            output.append(r[i])

        return output


    def encryption(self, plaintext):

        arr = []
        for i in range(8):
            arr.append(plaintext[self.IP[i]-1])

        arr1 = self.core_function(arr, self.key1)

        after_swap = self.swap(arr1, int(len(arr1)/2))

        arr2 = self.core_function(after_swap, self.key2)

        ciphertext = []
        for i in range(8):
            ciphertext.append(arr2[self.IP_inv[i]-1])

        return ciphertext


    def decryption(self, ciphertext):

        arr = []
        for i in range(8):
            arr.append(ciphertext[self.IP[i]-1])

        arr1 = self.core_function(arr, self.key2)

        after_swap = self.swap(arr1, int(len(arr1)/2))

        arr2 = self.core_function(after_swap, self.key1)

        plaintext = []
        for i in range(8):
            plaintext.append(arr2[self.IP_inv[i]-1])

        return plaintext


    def key_generation(self):

        key_ = []
        for i in range(10):
            key_.append(self.key[self.P10[i]-1])

        Ls = []
        Rs = []

        for i in range(5):
            Ls.append(key_[i])
            Rs.append(key_[i+5])

        Ls_1 = self.shift(Ls,1)
        Rs_1 = self.shift(Rs,1)

        key_ = Ls_1 + Rs_1

        for i in range(8):
            self.key1[i] = key_[self.P8[i]-1]

        Ls_2 = self.shift(Ls_1,2)
        Rs_2 = self.shift(Rs_1,2)

        key_ = Ls_2 + Rs_2

        for i in range(8):
            self.key2[i] = key_[self.P8[i]-1]

        print("Your Key-1 :")
        for i in range(8):
            print(self.key1[i], end=" ")
        print()

        print("Your Key-2 :")
        for i in range(8):
            print(self.key2[i], end=" ")
        print()


sdes = SDES()
sdes.key_generation()

plaintext = [1,0,0,1,0,1,1,1]

print("\nYour plain Text is :")
for i in range(8):
    print(plaintext[i], end=" ")

ciphertext = sdes.encryption(plaintext)

print("\nYour cipher Text is :")
for i in range(8):
    print(ciphertext[i], end=" ")

decrypted = sdes.decryption(ciphertext)

print("\nThe Decrypted Text is :")
for i in range(8):
    print(decrypted[i], end=" ")