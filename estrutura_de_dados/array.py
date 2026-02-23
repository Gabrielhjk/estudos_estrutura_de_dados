# o codigo foi feito dentro do node via terminal

'''
const a = new ArrayBuffer(8)

# executando a variavel 'a'
a
ArrayBuffer {
  [Uint8Contents]: <00 00 00 00 00 00 00 00>,
  byteLength: 8

# criando as viwes, formas de ver esse array buffer
const a32 = new Uint32Array(a)

# executando a variavel 'a32'
a32
Uint32Array(2) [ 0, 0 ] #aqui representa dois blocos de 4 bytes

# outra view com 8 bits
const a8 = new Uint8Array(a)

# executando a variavel 'a8'
a8
Uint8Array(8) [
  0, 0, 0, 0,
  0, 0, 0, 0
] #aqui representa 8 blocos de 1 byte cada

# O espaço da memória é a mesma, oque muda é apenas a forma de ver o array
# também é possível manipular esses elementos

a32[0] = 4294967295 # valor maximo que 4 bytes suporta

# executando a variavel 'a32'
a32
Uint32Array(2) [ 4294967295, 0 ]

# executando a variavel 'a8'
a8
Uint8Array(8) [
  255, 255, 255, 255,
    0,   0,   0,   0
]
# 255 é o valor maximo que 1 byte suporta
'''
