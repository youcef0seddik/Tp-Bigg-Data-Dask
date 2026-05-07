import matplotlib.pyplot as plt


def plot_performance(results):

    methods = []
    times = []
    memory = []

    for method, rows, fare, time_taken, mem in results:

        methods.append(method)
        times.append(time_taken)
        memory.append(mem)

    # رسم وقت التنفيذ
    plt.figure()

    plt.bar(methods, times)

    plt.title("Execution Time Comparison")
    plt.xlabel("Method")
    plt.ylabel("Time (seconds)")

    plt.savefig("execution_time.png")

    plt.close()

    # رسم استهلاك RAM
    plt.figure()

    plt.bar(methods, memory)

    plt.title("RAM Usage Comparison")
    plt.xlabel("Method")
    plt.ylabel("Memory (MB)")

    plt.savefig("ram_usage.png")

    plt.close()