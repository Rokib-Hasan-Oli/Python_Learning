def main() :
    result = cubeVolume(2)
    print("A cube with side length 2 has volume",result)

def cubeVolume(sideLength) :
    volume = sideLength ** 3
    return volume

main()
