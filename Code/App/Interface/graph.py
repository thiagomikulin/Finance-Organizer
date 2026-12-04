from kivy_garden.matplotlib.backend_kivyagg import FigureCanvasKivyAgg
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

from kivymd.uix.boxlayout import MDBoxLayout



class Graph(MDBoxLayout):
    def __init__(self, title, x_label, y_label, x_list, y_list_1, y_list_2=None, **kwargs):
        super().__init__(**kwargs)

        if len(y_list_1) < len(x_list):
            while len(y_list_1) < len(x_list):
                y_list_1.append(0)
        plt.plot(x_list,y_list_1, marker='.', markersize=10, color='green')

        if y_list_2:
            if len(y_list_2) < len(x_list):
                while len(y_list_2) < len(x_list):
                    y_list_2.append(0)
            plt.plot(x_list, y_list_2, marker='.', markersize=10, color='red')

        plt.gca().yaxis.set_major_locator(MaxNLocator(nbins=5))

        plt.ylabel(y_label)
        plt.xlabel(x_label)
        plt.title(title)
        plt.grid(True)

        self.add_widget(FigureCanvasKivyAgg(plt.gcf()))