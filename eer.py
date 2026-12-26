import numpy as np
import matplotlib.pyplot as plt
import gradio as gr

def p_f(s1,s2,color1,color2):
    try:
      a="good"
      if "__" in s1 or len(s1) > 40:
        raise ValueError()
      elif "__" in s2 or len(s2) > 40:
        raise ValueError()
      x = np.linspace(-10, 10, 400)
      y1 = eval(s2,{"__builtins__": {},"x": x, "np": np})
      y2 = eval(s1,{"__builtins__": {},"x": x, "np": np})
      fig, ax = plt.subplots()
      ax.plot(x, y1,color=color2)
      ax.plot(x, y2,color=color1)
      return fig,a
    except:
      fig,ax=plt.subplots()  
      a="not good！Error!"
      return fig,a
gr.Interface(p_f, [gr.Textbox(),gr.Textbox(),gr.Textbox(),gr.Textbox()],
[gr.Plot(),gr.Textbox()]).launch()
