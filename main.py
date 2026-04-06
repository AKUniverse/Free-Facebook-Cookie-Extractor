Aa='context'
AZ='res_text'
AY='Stopping... please wait for current batch.'
AX='c_user'
AW='https://m.facebook.com/'
AV='horizontal'
AU='Warning'
AT='Copy Cookies'
AS='📋 Copy Cookies'
AR='🛑 Stop'
AQ='🚀 Start Processing'
AP='Consolas'
AO='https://akuniverse.pages.dev/'
AN='Made with ❤️ by Ameer Khan'
AM='#e67e22'
AL='#0078D7'
AK='Settings'
AJ='cookies'
AI='username'
AH='password_input'
AG='username_input'
AF='browser_type_var'
AE=ValueError
A9='device_scale_factor'
A8='viewport'
A7='user_agent'
A6='Ready'
A5='<Leave>'
A4='<Enter>'
A3='hand2'
A2='italic'
A1='Processing.TButton'
A0='ManualExtract.TButton'
z='ManualOpen.TButton'
y='CopyBtn.TButton'
x='(0 IDs)'
w='text'
v='results_data'
u='password'
t='facebook_ids'
r='extract_btn'
q='name'
p='domcontentloaded'
o='cookie_boxes'
n='gray'
m='blue'
l='<Button-1>'
k='ManualReset.TButton'
j='5'
i='results_frame'
h='open_btn'
g='#666666'
f='#ffcccc'
e='Success.TButton'
d='Header.TLabel'
c='chrome'
b='browser_type'
a='use_custom_path'
Z='max_concurrent_tasks'
Y='custom_browser_path'
X=len
V='Error'
T=str
S='white'
R=''
Q='Helvetica'
P=1.
O=isinstance
N=None
M='normal'
J=False
H='bold'
G='Arial'
F='disabled'
E=Exception
C=hasattr
D=True
import tkinter as A
from tkinter import scrolledtext as U,ttk as B,messagebox as K,filedialog as Ab
import asyncio as W
from playwright.async_api import async_playwright as AA
import time,logging as I
from typing import Optional,Dict,List
import re,random as s
from threading import Thread as AB
import os as L,sys
from pathlib import Path
import webbrowser as AC,urllib.request,tempfile as Ac
from PIL import Image as AD,ImageTk
class Ad:
	MOBILE_DEVICES=['Pixel 5','Pixel 6','iPhone 12','iPhone 13','iPhone X','Samsung Galaxy S8','Samsung Galaxy S20','Samsung Galaxy S21','iPad Pro 11','iPhone 13 Pro'];MOBILE_USER_AGENTS=['Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/85.0.4183.109 Mobile/15E148 Safari/604.1','Mozilla/5.0 (Linux; Android 11; Pixel 5) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.91 Mobile Safari/537.36','Mozilla/5.0 (Linux; Android 12; SM-G998B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.120 Mobile Safari/537.36','Mozilla/5.0 (iPhone; CPU iPhone OS 15_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.0 Mobile/15E148 Safari/604.1','Mozilla/5.0 (Linux; Android 10; SM-G981B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.162 Mobile Safari/537.36']
	def __init__(A):A.setup_logging();A.copy_buttons={};A.settings={a:J,Y:R,b:c,t:R,u:R,v:[],Z:5};A.is_running=J;A.manual_sessions={};A.load_settings();A.MAX_CONCURRENT_TASKS=A.settings.get(Z,5);A.setup_gui();A.set_favicon();A.update_ui_with_loaded_settings()
	def get_settings_path(C):B=L.getenv('LOCALAPPDATA');A=L.path.join(B,'FacebookCookieManager');L.makedirs(A,exist_ok=D);return L.path.join(A,'settings.json')
	def load_settings(A):
		try:
			B=A.get_settings_path()
			if L.path.exists(B):
				import json
				with open(B,'r')as C:D=json.load(C);A.settings.update(D)
			else:I.info('No existing settings file found, using defaults')
		except E as F:I.warning(f"Could not load settings: {F}")
	def update_ui_with_loaded_settings(B):
		try:
			B._updating_ui=D
			if C(B,'use_default_var'):H=B.settings.get(a,J);B.use_default_var.set(not H)
			if C(B,AF):K=B.settings.get(b,c);B.browser_type_var.set(K)
			if C(B,'custom_path_var'):L=B.settings.get(Y,R);B.custom_path_var.set(L)
			if C(B,AG):N=B.settings.get(t,R);B.username_input.delete(P,A.END);B.username_input.insert(P,N);B.update_facebook_ids_count()
			if C(B,AH):O=B.settings.get(u,R);B.password_input.delete(0,A.END);B.password_input.insert(0,O)
			if C(B,'threads_var'):Q=B.settings.get(Z,5);B.threads_var.set(T(Q))
			if C(B,i):S=B.settings.get(v,[]);B.restore_results_data(S)
			if C(B,'custom_path_entry')and C(B,'browse_button'):G=not B.use_default_var.get();B.custom_path_entry.configure(state=M if G else F);B.browse_button.configure(state=M if G else F)
		except E as U:I.warning(f"Could not update UI with loaded settings: {U}")
		finally:B._updating_ui=J
	def get_current_results_data(J):
		K=[]
		try:
			if C(J,i):
				for L in J.results_frame.winfo_children():
					if O(L,B.Frame):
						G=N;H=N
						for F in L.winfo_children():
							if O(F,B.Frame):
								for D in F.winfo_children():
									if O(D,B.Label)and D.cget(w).startswith('✓'):G=D.cget(w)[2:].strip();break
							elif O(F,B.Frame):
								for D in F.winfo_children():
									if O(D,U.ScrolledText):H=D.get(P,A.END).strip();break
						if G and H:K.append({AI:G,AJ:H})
		except E as M:I.warning(f"Error getting results data: {M}")
		return K
	def restore_results_data(A,results_data):
		try:
			A.clear_results()
			for B in results_data:
				C=B.get(AI,R);D=B.get(AJ,R)
				if C and D:A.update_output_with_copy(C,D)
		except E as F:I.warning(f"Error restoring results data: {F}")
	def on_facebook_ids_changed(A,event=N):A.update_facebook_ids_count();A.auto_save_settings()
	def update_facebook_ids_count(B):
		try:
			C=B.username_input.get(P,A.END).strip()
			if C:F=[id.strip()for id in C.splitlines()if id.strip()];D=X(F);B.facebook_count_var.set(f"({D} ID{"s"if D!=1 else R})")
			else:B.facebook_count_var.set(x)
		except E:B.facebook_count_var.set(x)
	def save_settings(B,show_message=D):
		F=show_message
		try:
			H=not B.use_default_var.get();J=B.custom_path_var.get();B.settings[a]=H;B.settings[Y]=J
			if C(B,AF):B.settings[b]=B.browser_type_var.get()
			try:
				D=int(B.threads_var.get())
				if 1<=D<=10:B.settings[Z]=D;B.MAX_CONCURRENT_TASKS=D
				else:raise AE('Threads must be between 1 and 10')
			except AE:B.settings[Z]=5;B.threads_var.set(j);B.MAX_CONCURRENT_TASKS=5
			if C(B,AG):L=B.username_input.get(P,A.END).strip();B.settings[t]=L
			if C(B,AH):M=B.password_input.get();B.settings[u]=M
			B.settings[v]=B.get_current_results_data();N=B.get_settings_path();import json
			with open(N,'w')as O:json.dump(B.settings,O,indent=2)
			if F:K.showinfo(AK,'Settings saved successfully!')
		except E as G:
			I.error(f"Could not save settings: {G}")
			if F:K.showerror(V,f"Could not save settings: {G}")
	def setup_logging(A):I.basicConfig(level=I.INFO,format='%(asctime)s - %(levelname)s - %(message)s',handlers=[I.StreamHandler()])
	def set_favicon(G):
		K='.ico';H='124010.ico'
		try:
			if C(sys,'_MEIPASS'):B=L.path.join(sys._MEIPASS,H)
			else:B=L.path.join(L.path.dirname(__file__),H)
			if L.path.exists(B):G.root.iconbitmap(B);return
			M='https://cdn-icons-png.flaticon.com/512/124/124010.png'
			with Ac.NamedTemporaryFile(delete=J,suffix=K)as N:A=N.name
			urllib.request.urlretrieve(M,A);D=AD.open(A);D=D.resize((32,32),AD.Resampling.LANCZOS);F=A.replace(K,'_converted.ico');D.save(F,format='ICO',sizes=[(32,32),(16,16)]);G.root.iconbitmap(F)
			try:L.unlink(A);L.unlink(F)
			except:pass
		except E as O:I.warning(f"Could not set favicon: {O}")
	def setup_gui(C):M='CopiedCookie.TScrolledText';L='#218838';K='#28a745';I='#cccccc';G='active';C.root=A.Tk();C.root.title('Free Facebook Cookie Extractor V4.0');C.root.geometry('800x650');E=B.Style();E.theme_use('clam');E.configure('TButton',padding=4);E.configure('TLabel',padding=3);E.configure(d,font=(Q,11,H));E.configure(e,foreground=S,background=K,font=(Q,12,H),padding=8);E.map(e,background=[(G,L),(F,I)]);E.configure(y,padding=3,width=12);E.configure('StartProcessing.TButton',font=(Q,12,H),foreground='red',padding=8);E.configure(M,fieldbackground=f,background=f);E.map(M,background=[(G,f),('!active',f)]);E.configure(z,foreground=S,background=AL,font=(Q,9,H),borderwidth=0);E.map(z,background=[(G,'#005a9e'),(F,I)],foreground=[(F,g)]);E.configure(A0,foreground=S,background=K,font=(Q,9,H),borderwidth=0);E.map(A0,background=[(G,L),(F,I)],foreground=[(F,g)]);E.configure(k,foreground=S,background=AM,font=(Q,9,H),borderwidth=0);E.map(k,background=[(G,'#d35400'),(F,I)],foreground=[(F,g)]);E.configure(A1,foreground=S,background='#dc3545',font=(Q,12,H),padding=8);E.map(A1,background=[(G,'#c82333'),(F,'#bdc3c7')]);J=B.Frame(C.root,padding=j);J.pack(fill=A.BOTH,expand=D);C.notebook=B.Notebook(J);C.notebook.pack(fill=A.BOTH,expand=D);C.main_tab=B.Frame(C.notebook);C.notebook.add(C.main_tab,text='Auto Cookie Manager');C.manual_tab=B.Frame(C.notebook);C.notebook.add(C.manual_tab,text='Manual Login');C.how_to_use_tab=B.Frame(C.notebook);C.notebook.add(C.how_to_use_tab,text='How to Use');C.settings_tab=B.Frame(C.notebook);C.notebook.add(C.settings_tab,text=AK);C.about_tab=B.Frame(C.notebook);C.notebook.add(C.about_tab,text='About');C.setup_main_tab();C.setup_manual_tab();C.setup_how_to_use_tab();C.setup_settings_tab();C.setup_about_tab();C.setup_footer()
	def setup_footer(B):C='#f0f0f0';B.footer_frame=A.Frame(B.root,bg=C,height=25);B.footer_frame.pack(side=A.BOTTOM,fill=A.X);B.credit_label=A.Label(B.footer_frame,text=AN,foreground=g,bg=C,font=(G,9,A2),cursor=A3);B.credit_label.pack(side=A.RIGHT,padx=15);B.credit_label.bind(l,B.open_akuniverse);B.credit_label.bind(A4,lambda e:B.credit_label.configure(foreground=AL,underline=D));B.credit_label.bind(A5,lambda e:B.credit_label.configure(foreground=g,underline=J))
	def on_credit_hover_enter(A,event=N):B=A.root.cget('bg');A.credit_label.configure(foreground=m,underline=D,bg=B)
	def on_credit_hover_leave(A,event=N):B=A.root.cget('bg');A.credit_label.configure(foreground=n,underline=J,bg=B)
	def open_akuniverse(A,event=N):AC.open(AO)
	def setup_main_tab(C):R='<KeyRelease>';F=B.LabelFrame(C.main_tab,text='Input',padding=j);F.pack(fill=A.X,padx=5,pady=5);J=B.Frame(F);J.pack(fill=A.X);B.Label(J,text='Facebook IDs (one per line):',style=d).pack(side=A.LEFT);C.facebook_count_var=A.StringVar(value=x);C.facebook_count_label=B.Label(J,textvariable=C.facebook_count_var,foreground=m);C.facebook_count_label.pack(side=A.RIGHT);C.username_input=U.ScrolledText(F,width=60,height=6);C.username_input.pack(fill=A.X,pady=(2,5));C.username_input.bind(R,C.on_facebook_ids_changed);C.username_input.bind(l,C.on_facebook_ids_changed);G=B.Frame(F);G.pack(fill=A.X,pady=2);B.Label(G,text='Password:',style=d).pack(side=A.LEFT);C.password_input=B.Entry(G,width=40,font=(AP,10));C.password_input.pack(side=A.LEFT,padx=(10,5));C.password_input.bind(R,C.auto_save_settings);C.quick_save_btn=B.Button(G,text='💾 Save',command=lambda:C.save_settings(show_message=D),width=8);C.quick_save_btn.pack(side=A.RIGHT);C.filter_login_var=A.BooleanVar(value=D);C.filter_cb=B.Checkbutton(F,text='Only show results if logged in (contains c_user=)',variable=C.filter_login_var);C.filter_cb.pack(fill=A.X,pady=(5,0),padx=5);K=B.Frame(C.main_tab);K.pack(fill=A.X,padx=10,pady=10);L=B.Frame(K);L.pack(fill=A.X,pady=(0,10));C.start_button=B.Button(L,text=AQ,command=C.start_processing,style=e,width=25);C.start_button.pack(side=A.LEFT,padx=5,expand=D);C.stop_button=B.Button(L,text=AR,command=C.stop_processing,style=k,width=15);C.stop_button.pack_forget();I=B.Frame(K);I.pack(fill=A.X);O=B.Frame(I);O.pack(side=A.LEFT);C.clear_button=B.Button(O,text='🗑 Clear All',command=C.clear_all,width=12);C.clear_button.pack(side=A.LEFT,padx=(0,10));C.progress_var=A.StringVar(value=A6);C.progress_label=B.Label(I,textvariable=C.progress_var,font=(Q,10,H),foreground='#555');C.progress_label.pack(side=A.LEFT,expand=D);M=B.Frame(I);M.pack(side=A.RIGHT);C.copy_all_cookies_btn=B.Button(M,text=AS,command=C.copy_all_cookies,width=15);C.copy_all_cookies_btn.pack(side=A.RIGHT,padx=(5,0));C.copy_all_with_accounts_btn=B.Button(M,text='👤 Copy with IDs',command=C.copy_all_with_accounts_and_password,width=15);C.copy_all_with_accounts_btn.pack(side=A.RIGHT);N=B.LabelFrame(C.main_tab,text='Results',padding=j);N.pack(fill=A.BOTH,expand=D,padx=5,pady=(0,5));E=A.Canvas(N);P=B.Scrollbar(N,orient='vertical',command=E.yview);C.results_frame=B.Frame(E);C.results_frame.bind('<Configure>',lambda e:E.configure(scrollregion=E.bbox('all')));E.create_window((0,0),window=C.results_frame,anchor='nw',width=740);E.configure(yscrollcommand=P.set);P.pack(side=A.RIGHT,fill=A.Y);E.pack(side=A.LEFT,fill=A.BOTH,expand=D)
	def setup_settings_tab(C):N='write';F=B.LabelFrame(C.settings_tab,text='Browser Configuration',padding='10');F.pack(fill=A.X,padx=10,pady=10);G=B.Frame(F);G.pack(fill=A.X,pady=5);C.use_default_var=A.BooleanVar(value=not C.settings.get(a,J));C.default_radio=B.Radiobutton(G,text='Use System Chrome (Recommended)',variable=C.use_default_var,value=D,command=C.on_path_option_changed);C.default_radio.pack(anchor=A.W);H=B.Frame(G);H.pack(fill=A.X,padx=20,pady=2);C.browser_type_var=A.StringVar(value=C.settings.get(b,c));C.chrome_radio=B.Radiobutton(H,text='Google Chrome',variable=C.browser_type_var,value=c,command=C.auto_save_settings);C.chrome_radio.pack(side=A.LEFT,padx=(0,20));C.edge_radio=B.Radiobutton(H,text='Microsoft Edge',variable=C.browser_type_var,value='msedge',command=C.auto_save_settings);C.edge_radio.pack(side=A.LEFT);I=B.Frame(F);I.pack(fill=A.X,pady=5);C.custom_radio=B.Radiobutton(I,text='Use Custom Browser Path',variable=C.use_default_var,value=J,command=C.on_path_option_changed);C.custom_radio.pack(anchor=A.W);K=B.Frame(I);K.pack(fill=A.X,padx=20,pady=5);C.custom_path_var=A.StringVar(value=C.settings[Y]);C.custom_path_entry=B.Entry(K,textvariable=C.custom_path_var,width=50);C.custom_path_entry.pack(side=A.LEFT,fill=A.X,expand=D);C.custom_path_var.trace_add(N,C.auto_save_settings);C.browse_button=B.Button(K,text='Browse...',command=C.browse_for_browser);C.browse_button.pack(side=A.RIGHT,padx=(5,0));L=B.LabelFrame(C.settings_tab,text='Performance Settings',padding='10');L.pack(fill=A.X,padx=10,pady=10);E=B.Frame(L);E.pack(fill=A.X,pady=5);B.Label(E,text='Concurrent Browser Threads:',style=d).pack(side=A.LEFT);C.threads_var=A.StringVar(value=T(C.settings.get(Z,5)));C.threads_entry=B.Entry(E,textvariable=C.threads_var,width=10);C.threads_entry.pack(side=A.LEFT,padx=(10,0));C.threads_var.trace_add(N,C.auto_save_settings);B.Label(E,text='(Default: 5, Range: 1-10)',foreground=n).pack(side=A.LEFT,padx=(10,0));M=B.Frame(C.settings_tab);M.pack(fill=A.X,padx=10,pady=10);C.save_button=B.Button(M,text='Save Settings',command=C.save_settings);C.save_button.pack(side=A.RIGHT);C.on_path_option_changed();C.update_browser_radio_state()
	def setup_about_tab(M):T='#25D366';S='underline';C=A.Frame(M.about_tab);C.pack(fill=A.BOTH,expand=D,padx=20,pady=20);I=A.Frame(C);I.pack(fill=A.X,pady=(0,20));U=A.Label(I,text='Free Facebook Cookie Extractor',font=(G,24,H),fg='#2c3e50');U.pack();V=A.Label(I,text='Version 1.0',font=(G,12),fg='#7f8c8d');V.pack(pady=(5,0));N=A.LabelFrame(C,text='About',font=(G,12,H));N.pack(fill=A.X,pady=(0,20));W='Free Facebook Cookie Extractor is a powerful, open-source tool designed to help you extract Facebook \nsession cookies across multiple accounts efficiently. This application uses mobile browser \nsimulation to mimic real user behavior while maintaining security.\n\nKey Features:\n🚀 Multi-account batch processing\n📱 Mobile browser (iPhone/Pixel) simulation\n💾 Automatic results saving & filtering\n🛠 4 Independent manual login labs\n🔒 100% Free & Open Source';X=A.Label(N,text=W,font=(G,10),justify=A.LEFT,wraplength=600);X.pack(padx=10,pady=10);O=A.LabelFrame(C,text='Developer',font=(G,12,H));O.pack(fill=A.X,pady=(0,20));B=A.Frame(O);B.pack(fill=A.X,padx=10,pady=10);Y=A.Label(B,text=AN,font=(G,14,H),fg='#e74c3c');Y.pack();Z=A.Label(B,text='Founder of AK Universe',font=(G,12,A2),fg='#8e44ad');Z.pack(pady=(5,0));J=A.Frame(B);J.pack(pady=(10,0));a=A.Label(J,text='Developed by: ',font=(G,11,H));a.pack(side=A.LEFT);b=A.Label(J,text='AK Universe',font=(G,11,H),fg='#27ae60');b.pack(side=A.LEFT);K=A.Frame(B);K.pack(pady=(10,0));c=A.Label(K,text='Visit: ',font=(G,10));c.pack(side=A.LEFT);E=A.Label(K,text=AO,font=(G,10,S),fg=m,cursor=A3);E.pack(side=A.LEFT);E.bind(l,M.open_akuniverse);E.bind(A4,lambda e:E.configure(fg='darkblue'));E.bind(A5,lambda e:E.configure(fg=m));P=A.Frame(B);P.pack(pady=(10,0));d=A.Label(P,text='This software is completely FREE!',font=(G,12,H),fg='#f39c12');d.pack();L=A.Frame(B);L.pack(pady=(10,0));e=A.Label(L,text='Join Community: ',font=(G,10,H));e.pack(side=A.LEFT);F=A.Label(L,text='WhatsApp Channel',font=(G,10,S),fg=T,cursor=A3);F.pack(side=A.LEFT);F.bind(l,lambda e:AC.open('https://whatsapp.com/channel/0029VbAfOKJ65yD8bdRTf63I'));F.bind(A4,lambda e:F.configure(fg='#128C7E'));F.bind(A5,lambda e:F.configure(fg=T));Q=A.LabelFrame(C,text='Disclaimer',font=(G,12,H));Q.pack(fill=A.X,pady=(0,20));f="This software is provided for educational and legitimate business purposes only. \nUsers are responsible for complying with Facebook's Terms of Service and applicable laws. \nThe developer assumes no responsibility for misuse of this application.";g=A.Label(Q,text=f,font=(G,9),justify=A.LEFT,wraplength=600,fg=AM);g.pack(padx=10,pady=10);R=A.Frame(C);R.pack(fill=A.X,pady=(20,0));h=A.Label(R,text='© 2025 Ameer Khan. All rights reserved.',font=(G,9),fg='#95a5a6');h.pack()
	def on_path_option_changed(A):B=not A.use_default_var.get();A.custom_path_entry.configure(state=M if B else F);A.browse_button.configure(state=M if B else F);A.update_browser_radio_state();A.auto_save_settings()
	def update_browser_radio_state(A):
		D=A.use_default_var.get();B=M if D else F
		if C(A,'chrome_radio'):A.chrome_radio.configure(state=B)
		if C(A,'edge_radio'):A.edge_radio.configure(state=B)
	def auto_save_settings(A,*B):
		if C(A,'_updating_ui')and A._updating_ui:return
		if C(A,'_auto_save_job'):A.root.after_cancel(A._auto_save_job)
		A._auto_save_job=A.root.after(1000,A._perform_auto_save)
	def _perform_auto_save(A):
		try:A.save_settings(show_message=J)
		except E as B:I.warning(f"Auto-save failed: {B}")
	def browse_for_browser(B):
		A=Ab.askopenfilename(title='Select Browser Executable',filetypes=[('Executable files','*.exe'),('All files','*.*')])
		if A:B.custom_path_var.set(A)
	async def launch_browser(A,playwright):
		C=playwright
		try:
			if A.settings.get(a)and A.settings.get(Y):
				B=A.settings[Y]
				if L.path.exists(B):return await C.chromium.launch(headless=J,executable_path=B)
				else:I.warning(f"Custom browser path does not exist: {B}")
			D=A.settings.get(b,c);return await C.chromium.launch(headless=J,channel=D)
		except E as F:raise E(f"Could not launch browser: {T(F)}")
	def copy_to_clipboard(A,cookies,button):
		B=button
		for C in A.copy_buttons.values():
			if C!=B:C.configure(text=AT,style=y)
		A.reset_all_cookie_boxes();A.root.clipboard_clear();A.root.clipboard_append(cookies);B.configure(text='Copied!',style=e);A.highlight_cookie_box(B)
	def reset_all_cookie_boxes(A):
		try:
			if C(A,o):
				for B in A.cookie_boxes.values():B.configure(bg=S);B.configure(selectbackground=S)
		except E:pass
	def highlight_cookie_box(A,button):
		try:
			B=N
			for(F,G)in A.copy_buttons.items():
				if G==button:B=F;break
			if B and C(A,o)and B in A.cookie_boxes:D=A.cookie_boxes[B];D.configure(bg=f);D.configure(selectbackground='#ffaaaa')
		except E:pass
	def copy_all_cookies(A):
		G='Copy All'
		try:
			D=[]
			if C(A,i):
				for F in A.results_frame.winfo_children():
					if O(F,B.Frame):A._find_cookies_in_widget(F,D)
			if D:H='\n\n'.join(D);A.root.clipboard_clear();A.root.clipboard_append(H);K.showinfo(G,f"Copied {X(D)} sets of cookies to clipboard!")
			else:K.showinfo(G,'No cookies found to copy.')
		except E as I:K.showerror(V,f"Failed to copy cookies: {T(I)}")
	def _find_cookies_in_widget(F,widget,all_cookies):
		D=all_cookies;B=widget
		try:
			if O(B,U.ScrolledText):
				C=B.get(P,A.END).strip()
				if C and X(C)>10:D.append(C)
			else:
				for G in B.winfo_children():F._find_cookies_in_widget(G,D)
		except E:pass
	def copy_all_with_accounts_and_password(A):
		J='Copy All with Account & Password'
		try:
			F=A.password_input.get().strip()
			if not F:K.showwarning(AU,'Please enter a password first!');return
			D=[]
			if C(A,i):
				for G in A.results_frame.winfo_children():
					if O(G,B.Frame):
						H,I=A._extract_account_data(G)
						if H and I:D.append(f"Account: {H}\nPassword: {F}\nCookies: {I}\n")
			if D:L='\n'+'='*50+'\n'.join(D);A.root.clipboard_clear();A.root.clipboard_append(L);K.showinfo(J,f"Copied {X(D)} accounts with cookies and password to clipboard!")
			else:K.showinfo(J,'No data found to copy.')
		except E as M:K.showerror(V,f"Failed to copy data: {T(M)}")
	def _extract_account_data(A,widget):
		A._temp_username=N;A._temp_cookies=N
		try:A._search_for_account_info(widget)
		except E:pass
		return A._temp_username,A._temp_cookies
	def _search_for_account_info(D,widget):
		C=widget
		try:
			if O(C,B.Label):
				G=C.cget(w)
				if G.startswith('✓'):D._temp_username=G[2:].strip()
			elif O(C,U.ScrolledText):
				F=C.get(P,A.END).strip()
				if F and X(F)>10:D._temp_cookies=F
			for H in C.winfo_children():D._search_for_account_info(H)
		except E:pass
	def update_output_with_copy(D,username,cookies):
		J=cookies;I=username;E=B.Frame(D.results_frame);E.pack(fill=A.X,padx=5,pady=2);K=B.Frame(E);K.pack(fill=A.X,pady=(2,0));B.Label(K,text=f"✓ {I}",style=d).pack(side=A.LEFT);G=B.Button(K,text=AT,style=y,command=lambda b=N:D.copy_to_clipboard(J,b));G.configure(command=lambda:D.copy_to_clipboard(J,G));G.pack(side=A.RIGHT);D.copy_buttons[I]=G;L=B.Frame(E);L.pack(fill=A.X,pady=2);H=U.ScrolledText(L,height=2,width=60,bg=S);H.pack(fill=A.X);H.insert(A.END,J);H.configure(state=F)
		if not C(D,o):D.cookie_boxes={}
		D.cookie_boxes[I]=H;B.Separator(E,orient=AV).pack(fill=A.X,pady=3)
	async def process_accounts_async(A,accounts):
		B=accounts
		for C in range(0,X(B),A.MAX_CONCURRENT_TASKS):
			if not A.is_running:break
			D=B[C:C+A.MAX_CONCURRENT_TASKS];E=[A.process_single_account(B,C)for(B,C)in D];await W.gather(*E)
	async def process_single_account(A,username,password):
		B=username
		if not A.is_running:return
		try:
			C=await A.login_and_get_cookies_async(B,password)
			if not A.is_running:return
			if C:
				G=D
				if A.filter_login_var.get():
					if'c_user='not in C:G=J;I.info(f"Skipping {B}: No c_user found in cookies (login failed)")
				if G:A.root.after(0,lambda:A.update_output_with_copy(B,C));I.info(f"Successfully retrieved cookies for {B}")
				else:A.root.after(0,lambda:A.show_error(B,'Login failed (c_user missing)'))
		except E as F:H=f"Failed - {B}: {T(F)}\n";I.error(f"Error processing {B}: {T(F)}");A.root.after(0,lambda:A.show_error(B,T(F)))
	def show_error(D,username,error):C=B.Frame(D.results_frame);C.pack(fill=A.X,padx=5,pady=2);B.Label(C,text=f"❌ {username} - Failed",foreground='red').pack(anchor=A.W);B.Label(C,text=error,foreground=n).pack(anchor=A.W,padx=(20,0));B.Separator(C,orient=AV).pack(fill=A.X,pady=3)
	async def login_and_get_cookies_async(C,username,password):
		async with AA()as J:
			B=N
			try:
				F=C.get_random_device_config();B=await C.launch_browser(J);G=await B.new_context(user_agent=F[A7],viewport=F[A8],device_scale_factor=F[A9],is_mobile=D);A=await G.new_page();await A.goto(AW,wait_until=p);K=A.url;await A.fill('input[name="email"]',username.strip());await A.fill('input[name="pass"]',password);L=['button[name="login"]','input[type="submit"][value="Log In"]','div[role="button"][aria-label="Log in"]']
				for M in L:
					try:
						H=await A.wait_for_selector(M,timeout=2000)
						if H:
							async with A.expect_navigation(wait_until=p,timeout=30000)as O:await H.click()
							await O.value;await A.wait_for_function(f'window.location.href !== "{K}"',timeout=30000);await A.wait_for_load_state(p,timeout=30000);await A.wait_for_timeout(200);P=await G.cookies();I=C.format_cookies(P)
							if I:return I
							break
					except E:continue
				raise E('Failed to get cookies after login')
			finally:
				if B:await B.close()
	def get_random_device_config(A):B=s.choice(A.MOBILE_DEVICES);C=s.choice(A.MOBILE_USER_AGENTS);return{'device':B,A7:C,A8:{'width':375,'height':667},A9:s.choice([1,2,3])}
	def format_cookies(D,cookies):
		C=['dpr','datr','sb',AX,'xs','fr','ps_l','ps_n','wd','presence'];B=[]
		for A in cookies:
			if A[q]in C:B.append(f"{A[q]}={A["value"]}")
		return';'.join(B)
	def start_processing(B):
		if B.is_running:return
		C=B.username_input.get('1.0',A.END);E=B.password_input.get()
		if not B.validate_inputs(C,E):return
		B.is_running=D;B.clear_results();B.start_button.configure(text='⏳ Processing...',style=A1,state=F);B.stop_button.pack(side=A.LEFT,padx=5);B.stop_button.configure(state=M);B.progress_var.set('Processing...');G=[(A.strip(),E)for A in C.splitlines()if A.strip()]
		def H():W.run(B.process_accounts_async(G));B.root.after(0,B.processing_complete)
		AB(target=H,daemon=D).start()
	def stop_processing(A):
		if A.is_running:A.is_running=J;A.progress_var.set(AY);A.stop_button.configure(state=F,text='Stopping...')
	def clear_results(A):
		for B in A.results_frame.winfo_children():B.destroy()
		A.copy_buttons.clear()
		if C(A,o):A.cookie_boxes.clear()
	def validate_inputs(A,usernames,password):
		if not usernames.strip():K.showerror(V,'Please enter Facebook ID(s)');return J
		if not password:K.showerror(V,'Please enter password');return J
		return D
	def format_cookies(D,cookies):
		C=[AX,'xs','fr','datr','sb'];B=[]
		for A in cookies:
			if A[q]in C:B.append(f"{A[q]}={A["value"]}")
		return';'.join(B)
	def processing_complete(A):
		A.is_running=J;A.start_button.configure(text=AQ,style=e,state=M);A.stop_button.pack_forget();A.stop_button.configure(text=AR,state=M)
		if A.progress_var.get()==AY:A.progress_var.set('Stopped')
		else:A.progress_var.set('Processing complete')
	def clear_all(B):B.username_input.delete(P,A.END);B.password_input.delete(0,A.END);B.clear_results();B.progress_var.set(A6)
	def setup_manual_tab(C):
		G=B.Frame(C.manual_tab,padding='15');G.pack(fill=A.BOTH,expand=D);L=B.Frame(G);L.pack(fill=A.X,pady=(0,10));B.Label(L,text='Multi-Session Manual Extraction',font=(Q,14,H)).pack(side=A.LEFT);C.manual_status_var=A.StringVar(value=A6);B.Label(L,textvariable=C.manual_status_var,font=(Q,10,A2)).pack(side=A.RIGHT);B.Label(G,text="Open browsers, login, and extract. Use 'Reset' if a button gets stuck.",foreground=n).pack(fill=A.X,pady=(0,10));I=B.Frame(G);I.pack(fill=A.BOTH,expand=D);C.manual_controls={}
		for E in range(1,5):N=(E-1)//2;O=(E-1)%2;J=B.LabelFrame(I,text=f"Browser Session {E}",padding='10');J.grid(row=N,column=O,padx=5,pady=5,sticky='nsew');I.grid_columnconfigure(O,weight=1);I.grid_rowconfigure(N,weight=1);K=B.Frame(J);K.pack(fill=A.X,pady=(0,5));R=B.Button(K,text=f"🌐 Open {E}",style=z,command=lambda idx=E:C.open_manual_browser(idx));R.pack(side=A.LEFT,padx=2);T=B.Button(K,text=f"📥 Extract {E}",state=F,style=A0,command=lambda idx=E:C.extract_manual_cookies(idx));T.pack(side=A.LEFT,padx=2);V=B.Button(K,text=f"🔄 Reset",style=k,command=lambda idx=E:C.reset_manual_controls(idx));V.pack(side=A.LEFT,padx=2);M=U.ScrolledText(J,height=4,bg=S,font=(AP,9));M.pack(fill=A.BOTH,expand=D,pady=5);B.Button(J,text=AS,command=lambda t=M:C.copy_to_clipboard_manual(t.get(P,A.END).strip())).pack(anchor=A.E);C.manual_controls[E]={h:R,r:T,AZ:M}
	def reset_manual_controls(A,index):
		B=index
		if B in A.manual_controls:C=A.manual_controls[B];C[h].configure(state=M);C[r].configure(state=F);A.manual_status_var.set(f"Session {B} reset")
	def setup_how_to_use_tab(C):B=U.ScrolledText(C.how_to_use_tab,font=(G,11),padx=15,pady=15,bg='#fafafa');B.pack(fill=A.BOTH,expand=D);E='\n       📘 How to Use - Free Facebook Cookie Extractor\n       =========================================\n\n       Welcome to Free Facebook Cookie Extractor! Follow these steps to get your cookies:\n\n       1️⃣ AUTO COOKIE MANAGER (Batch Processing)\n       ----------------------------------------\n       • Enter your Facebook IDs/Usernames (one per line) in the Input box.\n       • Type your Password in the password field.\n       • Check "Only show results if logged in" (Recommended).\n       • Click [🚀 Start Processing].\n       • Click [📋 Copy Cookies] once the batch is finished.\n\n       2️⃣ MANUAL LOGIN (Multiple Sessions)\n       ----------------------------------------\n       • Use this if accounts require 2FA or manual verification.\n       • Click [🌐 Open] for any available session.\n       • A browser will open; log in to Facebook as usual.\n       • Once logged in, click [📥 Extract] to grab the cookies.\n       • Use [🔄 Reset] if you want to close and restart a session.\n\n       3️⃣ SETTINGS\n       ----------------------------------------\n       • You can choose between Chrome and Edge.\n       • If you have a portable browser, select "Custom Browser Path".\n       • Adjustment "Concurrent Browser Threads" (Default: 5). \n         Higher threads = FasterExtraction, but uses more RAM.\n\n       💡 PRO TIPS:\n       • If extraction fails, try reducing the number of threads.\n       • Make sure your internet connection is stable.\n       • For many accounts, take short breaks between processing.\n\n       ----------------------------------------\n       Developed by Ameer Khan (AK Universe)\n       ';B.insert(A.END,E);B.configure(state=F)
	def open_manual_browser(A,index):
		B=index
		if B in A.manual_controls:A.manual_controls[B][h].configure(state=F)
		A.manual_status_var.set(f"Opening browser {B}...")
		async def E():await A._launch_manual_browser_async(B)
		def G():
			D=W.new_event_loop();W.set_event_loop(D)
			if not C(A,'manual_loops'):A.manual_loops={}
			A.manual_loops[B]=D;D.run_until_complete(E())
		AB(target=G,daemon=D).start()
	async def _launch_manual_browser_async(A,index):
		B=index
		try:
			G=await AA().start();C=await A.launch_browser(G);F=A.get_random_device_config();H=await C.new_context(user_agent=F[A7],viewport=F[A8],device_scale_factor=F[A9],is_mobile=D);A.manual_sessions[B]={'pw':G,'browser':C,Aa:H};L=await H.new_page();await L.goto(AW,wait_until=p);A.root.after(0,lambda:A.manual_controls[B][r].configure(state=M));A.root.after(0,lambda:A.manual_status_var.set(f"Browser {B} open. Please log in."));C.on('disconnected',lambda b,idx=B:A._on_browser_disconnected(idx))
			while C.is_connected():await W.sleep(1)
		except E as J:I.error(f"Error in manual browser {B}: {J}");A.root.after(0,lambda:K.showerror(V,f"Could not launch browser {B}: {J}"));A.root.after(0,lambda:A.manual_controls[B][h].configure(state=M));A.root.after(0,lambda:A.manual_status_var.set(f"Error opening browser {B}"))
	def _on_browser_disconnected(A,index):
		B=index
		if B in A.manual_controls:A.root.after(0,lambda:A.manual_controls[B][r].configure(state=F));A.root.after(0,lambda:A.manual_controls[B][h].configure(state=M))
		A.root.after(0,lambda:A.manual_status_var.set(f"Browser {B} closed"))
	def extract_manual_cookies(B,index):
		A=index
		if A not in B.manual_sessions or A not in B.manual_loops:K.showwarning(AU,f"Session {A} not found.");return
		B.manual_status_var.set(f"Extracting cookies from {A}...");W.run_coroutine_threadsafe(B._extract_cookies_async(A),B.manual_loops[A])
	async def _extract_cookies_async(B,index):
		C=index
		try:
			H=B.manual_sessions[C];J=await H[Aa].cookies();D=B.format_cookies(J);F=B.manual_controls[C][AZ]
			if D:B.root.after(0,lambda:F.delete(P,A.END));B.root.after(0,lambda:F.insert(A.END,D));B.root.after(0,lambda:B.manual_status_var.set(f"Cookies from {C} extracted!"))
			else:B.root.after(0,lambda:K.showwarning('Extraction',f"No cookies found in session {C}."));B.root.after(0,lambda:B.manual_status_var.set(f"Extraction {C} failed"))
		except E as G:I.error(f"Error extracting cookies from {C}: {G}");B.root.after(0,lambda:K.showerror(V,f"Extraction {C} failed: {G}"));B.root.after(0,lambda:B.manual_status_var.set(f"Error in extraction {C}"))
	def copy_to_clipboard_manual(A,text):
		if not text:return
		A.root.clipboard_clear();A.root.clipboard_append(text);K.showinfo('Copied','Cookies copied to clipboard!')
	def run(A):A.root.mainloop()
if __name__=='__main__':Ae=Ad();Ae.run()
