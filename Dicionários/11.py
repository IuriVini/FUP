z_real = float(input())
z_i = float(input())
w_real = float(input())
w_i = float(input())

soma = {}
soma['real'] = z_real + w_real
soma['imaginario'] = z_i + w_i

sub = {}
sub['real'] = z_real - w_real
sub['imaginario'] = z_i - w_i

produto = {}
produto['real'] = (z_real * w_real) - (z_i * w_i)
produto['imaginario'] = (z_real * w_i) + (z_i * w_real)

modulo_z = (z_real ** 2 + (z_i ** 2)) **0.5
modulo_w = (w_real ** 2 + (w_i ** 2)) **0.5

print(soma)
print(sub)
print(produto)
print(f"{modulo_z:.2f}")
print(f"{modulo_w:.2f}")