def main():
    countries = ['Denmark', 'Finland', 'Iceland', 'Norway', 'Sweden']
    populations = [5615000, 5439000, 324000, 5080000, 9609000]
    fishers = [1891, 2652, 3800, 11611, 1757]

    total_fishers = sum(fishers)
    total_population = sum(populations)

    # write your solution here

    for country, fishers_in_country in zip(countries, fishers):
        probability = fishers_in_country / total_fishers * 100
        print("%s %.2f%%" % (country, probability)) # modify this to print correct results

main()
