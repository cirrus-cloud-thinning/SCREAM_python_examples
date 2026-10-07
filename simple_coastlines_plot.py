import matplotlib.pyplot as plt
import cartopy.crs as ccrs

def main():
    fig, ax = plt.subplots(1,1, figsize=(7,5), subplot_kw=dict(projection=ccrs.PlateCarree()))
    ax.set_global()
    ax.coastlines()
    plt.savefig("../plots/global_map_outline.png", transparent=True)
    return fig

if __name__=="__main__":
    main()
