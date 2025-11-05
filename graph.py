import matplotlib.pyplot as plt

def shorten_names(names, max_len=10):
    short_names = []
    for name in names:
        if len(name) > max_len:
            short_names.append(name[:max_len-1] + "...")
        else:
            short_names.append(name)
    return short_names

def plot_prices(names, prices, product="Products"):
    short_names = shorten_names(names)
    
    plt.figure(figsize=(10, 6))
    plt.bar(short_names, prices, color='skyblue')
    plt.title(f"Prices of First {len(names)} '{product}' on Amazon")
    plt.xlabel("Product Names")
    plt.ylabel("Price (₹)")
    plt.xticks(rotation=30, ha='right')
    plt.show()
