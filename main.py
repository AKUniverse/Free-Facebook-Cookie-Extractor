AX='context'
AW='res_text'
AV='c_user'
AU='https://m.facebook.com/'
AT='horizontal'
AS='Warning'
AR='Copy Cookies'
AQ='📋 Copy Cookies'
AP='🚀 Start Processing'
AO='Consolas'
AN='https://akuniverse.pages.dev/'
AM='<Leave>'
AL='<Enter>'
AK='Made with ❤️ by Ameer Khan'
AJ='#e67e22'
AI='#0078D7'
AH='Facebook Cookie Manager'
AG='Settings'
AF='cookies'
AE='username'
AD='password_input'
AC='username_input'
AB='browser_type_var'
AA=ValueError
A6='device_scale_factor'
A5='viewport'
A4='user_agent'
A3='Ready'
A2='<Button-1>'
A1='italic'
A0='Processing.TButton'
z='ManualReset.TButton'
y='ManualExtract.TButton'
x='ManualOpen.TButton'
w='CopyBtn.TButton'
v='(0 IDs)'
u='text'
t='results_data'
s='password'
r='facebook_ids'
p='extract_btn'
o='name'
n='domcontentloaded'
m='cookie_boxes'
l='gray'
k='blue'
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
U='Error'
T=str
S='white'
R=''
Q='Helvetica'
P='normal'
O=1.
N=isinstance
M=None
K=False
J='Arial'
H='bold'
F='disabled'
E=Exception
D=True
C=hasattr
import tkinter as A
from tkinter import scrolledtext as V,ttk as B,messagebox as I,filedialog as AY
import asyncio as W
from playwright.async_api import async_playwright as A7
import time,logging as G
from typing import Optional,Dict,List
import re,random as q
from threading import Thread as A8
import os as L,sys
from pathlib import Path
import webbrowser as AZ,urllib.request,tempfile as Aa
from PIL import Image as A9,ImageTk
class Ab:
	MOBILE_DEVICES=['Pixel 5','Pixel 6','iPhone 12','iPhone 13','iPhone X','Samsung Galaxy S8','Samsung Galaxy S20','Samsung Galaxy S21','iPad Pro 11','iPhone 13 Pro'];MOBILE_USER_AGENTS=['Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/85.0.4183.109 Mobile/15E148 Safari/604.1','Mozilla/5.0 (Linux; Android 11; Pixel 5) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.91 Mobile Safari/537.36','Mozilla/5.0 (Linux; Android 12; SM-G998B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.120 Mobile Safari/537.36','Mozilla/5.0 (iPhone; CPU iPhone OS 15_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/15.0 Mobile/15E148 Safari/604.1','Mozilla/5.0 (Linux; Android 10; SM-G981B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.162 Mobile Safari/537.36']
	def __init__(A):A.setup_logging();A.copy_buttons={};A.settings={a:K,Y:R,b:c,r:R,s:R,t:[],Z:5};A.manual_sessions={};A.load_settings();A.MAX_CONCURRENT_TASKS=A.settings.get(Z,5);A.setup_gui();A.set_favicon();A.update_ui_with_loaded_settings()
	def get_settings_path(C):B=L.getenv('LOCALAPPDATA');A=L.path.join(B,'FacebookCookieManager');L.makedirs(A,exist_ok=D);return L.path.join(A,'settings.json')
	def load_settings(A):
		try:
			B=A.get_settings_path()
			if L.path.exists(B):
				import json
				with open(B,'r')as C:D=json.load(C);A.settings.update(D)
			else:G.info('No existing settings file found, using defaults')
		except E as F:G.warning(f"Could not load settings: {F}")
	def update_ui_with_loaded_settings(B):
		try:
			B._updating_ui=D
			if C(B,'use_default_var'):I=B.settings.get(a,K);B.use_default_var.set(not I)
			if C(B,AB):J=B.settings.get(b,c);B.browser_type_var.set(J)
			if C(B,'custom_path_var'):L=B.settings.get(Y,R);B.custom_path_var.set(L)
			if C(B,AC):M=B.settings.get(r,R);B.username_input.delete(O,A.END);B.username_input.insert(O,M);B.update_facebook_ids_count()
			if C(B,AD):N=B.settings.get(s,R);B.password_input.delete(0,A.END);B.password_input.insert(0,N)
			if C(B,'threads_var'):Q=B.settings.get(Z,5);B.threads_var.set(T(Q))
			if C(B,i):S=B.settings.get(t,[]);B.restore_results_data(S)
			if C(B,'custom_path_entry')and C(B,'browse_button'):H=not B.use_default_var.get();B.custom_path_entry.configure(state=P if H else F);B.browse_button.configure(state=P if H else F)
		except E as U:G.warning(f"Could not update UI with loaded settings: {U}")
		finally:B._updating_ui=K
	def get_current_results_data(J):
		K=[]
		try:
			if C(J,i):
				for L in J.results_frame.winfo_children():
					if N(L,B.Frame):
						H=M;I=M
						for F in L.winfo_children():
							if N(F,B.Frame):
								for D in F.winfo_children():
									if N(D,B.Label)and D.cget(u).startswith('✓'):H=D.cget(u)[2:].strip();break
							elif N(F,B.Frame):
								for D in F.winfo_children():
									if N(D,V.ScrolledText):I=D.get(O,A.END).strip();break
						if H and I:K.append({AE:H,AF:I})
		except E as P:G.warning(f"Error getting results data: {P}")
		return K
	def restore_results_data(A,results_data):
		try:
			A.clear_results()
			for B in results_data:
				C=B.get(AE,R);D=B.get(AF,R)
				if C and D:A.update_output_with_copy(C,D)
		except E as F:G.warning(f"Error restoring results data: {F}")
	def on_facebook_ids_changed(A,event=M):A.update_facebook_ids_count();A.auto_save_settings()
	def update_facebook_ids_count(B):
		try:
			C=B.username_input.get(O,A.END).strip()
			if C:F=[id.strip()for id in C.splitlines()if id.strip()];D=X(F);B.facebook_count_var.set(f"({D} ID{"s"if D!=1 else R})")
			else:B.facebook_count_var.set(v)
		except E:B.facebook_count_var.set(v)
	def save_settings(B,show_message=D):
		F=show_message
		try:
			J=not B.use_default_var.get();K=B.custom_path_var.get();B.settings[a]=J;B.settings[Y]=K
			if C(B,AB):B.settings[b]=B.browser_type_var.get()
			try:
				D=int(B.threads_var.get())
				if 1<=D<=10:B.settings[Z]=D;B.MAX_CONCURRENT_TASKS=D
				else:raise AA('Threads must be between 1 and 10')
			except AA:B.settings[Z]=5;B.threads_var.set(j);B.MAX_CONCURRENT_TASKS=5
			if C(B,AC):L=B.username_input.get(O,A.END).strip();B.settings[r]=L
			if C(B,AD):M=B.password_input.get();B.settings[s]=M
			B.settings[t]=B.get_current_results_data();N=B.get_settings_path();import json
			with open(N,'w')as P:json.dump(B.settings,P,indent=2)
			if F:I.showinfo(AG,'Settings saved successfully!')
		except E as H:
			G.error(f"Could not save settings: {H}")
			if F:I.showerror(U,f"Could not save settings: {H}")
	def setup_logging(A):G.basicConfig(level=G.INFO,format='%(asctime)s - %(levelname)s - %(message)s',handlers=[G.StreamHandler()])
	def set_favicon(H):
		J='.ico';I='124010.ico'
		try:
			if C(sys,'_MEIPASS'):B=L.path.join(sys._MEIPASS,I)
			else:B=L.path.join(L.path.dirname(__file__),I)
			if L.path.exists(B):H.root.iconbitmap(B);return
			M='https://cdn-icons-png.flaticon.com/512/124/124010.png'
			with Aa.NamedTemporaryFile(delete=K,suffix=J)as N:A=N.name
			urllib.request.urlretrieve(M,A);D=A9.open(A);D=D.resize((32,32),A9.Resampling.LANCZOS);F=A.replace(J,'_converted.ico');D.save(F,format='ICO',sizes=[(32,32),(16,16)]);H.root.iconbitmap(F)
			try:L.unlink(A);L.unlink(F)
			except:pass
		except E as O:G.warning(f"Could not set favicon: {O}")
	def setup_gui(C):M='CopiedCookie.TScrolledText';L='#218838';K='#28a745';I='#cccccc';G='active';C.root=A.Tk();C.root.title(AH);C.root.geometry('800x600');E=B.Style();E.theme_use('clam');E.configure('TButton',padding=4);E.configure('TLabel',padding=3);E.configure(d,font=(Q,11,H));E.configure(e,foreground=S,background=K,font=(Q,12,H),padding=8);E.map(e,background=[(G,L),(F,I)]);E.configure(w,padding=3,width=12);E.configure('StartProcessing.TButton',font=(Q,12,H),foreground='red',padding=8);E.configure(M,fieldbackground=f,background=f);E.map(M,background=[(G,f),('!active',f)]);E.configure(x,foreground=S,background=AI,font=(Q,9,H),borderwidth=0);E.map(x,background=[(G,'#005a9e'),(F,I)],foreground=[(F,g)]);E.configure(y,foreground=S,background=K,font=(Q,9,H),borderwidth=0);E.map(y,background=[(G,L),(F,I)],foreground=[(F,g)]);E.configure(z,foreground=S,background=AJ,font=(Q,9,H),borderwidth=0);E.map(z,background=[(G,'#d35400'),(F,I)],foreground=[(F,g)]);E.configure(A0,foreground=S,background='#dc3545',font=(Q,12,H),padding=8);E.map(A0,background=[(G,'#c82333'),(F,'#bdc3c7')]);J=B.Frame(C.root,padding=j);J.pack(fill=A.BOTH,expand=D);C.notebook=B.Notebook(J);C.notebook.pack(fill=A.BOTH,expand=D);C.main_tab=B.Frame(C.notebook);C.notebook.add(C.main_tab,text='Auto Cookie Manager');C.manual_tab=B.Frame(C.notebook);C.notebook.add(C.manual_tab,text='Manual Login');C.settings_tab=B.Frame(C.notebook);C.notebook.add(C.settings_tab,text=AG);C.about_tab=B.Frame(C.notebook);C.notebook.add(C.about_tab,text='About');C.setup_main_tab();C.setup_manual_tab();C.setup_settings_tab();C.setup_about_tab();C.setup_footer()
	def setup_footer(B):C='#f0f0f0';B.footer_frame=A.Frame(B.root,bg=C,height=25);B.footer_frame.pack(side=A.BOTTOM,fill=A.X);B.credit_label=A.Label(B.footer_frame,text=AK,foreground=g,bg=C,font=(J,9,A1),cursor='hand2');B.credit_label.pack(side=A.RIGHT,padx=15);B.credit_label.bind(A2,B.open_akuniverse);B.credit_label.bind(AL,lambda e:B.credit_label.configure(foreground=AI,underline=D));B.credit_label.bind(AM,lambda e:B.credit_label.configure(foreground=g,underline=K))
	def on_credit_hover_enter(A,event=M):B=A.root.cget('bg');A.credit_label.configure(foreground=k,underline=D,bg=B)
	def on_credit_hover_leave(A,event=M):B=A.root.cget('bg');A.credit_label.configure(foreground=l,underline=K,bg=B)
	def open_akuniverse(A,event=M):AZ.open(AN)
	def setup_main_tab(C):R='<KeyRelease>';F=B.LabelFrame(C.main_tab,text='Input',padding=j);F.pack(fill=A.X,padx=5,pady=5);J=B.Frame(F);J.pack(fill=A.X);B.Label(J,text='Facebook IDs (one per line):',style=d).pack(side=A.LEFT);C.facebook_count_var=A.StringVar(value=v);C.facebook_count_label=B.Label(J,textvariable=C.facebook_count_var,foreground=k);C.facebook_count_label.pack(side=A.RIGHT);C.username_input=V.ScrolledText(F,width=60,height=6);C.username_input.pack(fill=A.X,pady=(2,5));C.username_input.bind(R,C.on_facebook_ids_changed);C.username_input.bind(A2,C.on_facebook_ids_changed);G=B.Frame(F);G.pack(fill=A.X,pady=2);B.Label(G,text='Password:',style=d).pack(side=A.LEFT);C.password_input=B.Entry(G,width=40,font=(AO,10));C.password_input.pack(side=A.LEFT,padx=(10,5));C.password_input.bind(R,C.auto_save_settings);C.quick_save_btn=B.Button(G,text='💾 Save',command=lambda:C.save_settings(show_message=D),width=8);C.quick_save_btn.pack(side=A.RIGHT);C.filter_login_var=A.BooleanVar(value=D);C.filter_cb=B.Checkbutton(F,text='Only show results if logged in (contains c_user=)',variable=C.filter_login_var);C.filter_cb.pack(fill=A.X,pady=(5,0),padx=5);K=B.Frame(C.main_tab);K.pack(fill=A.X,padx=10,pady=10);N=B.Frame(K);N.pack(fill=A.X,pady=(0,10));C.start_button=B.Button(N,text=AP,command=C.start_processing,style=e,width=25);C.start_button.pack(padx=5);I=B.Frame(K);I.pack(fill=A.X);O=B.Frame(I);O.pack(side=A.LEFT);C.clear_button=B.Button(O,text='🗑 Clear All',command=C.clear_all,width=12);C.clear_button.pack(side=A.LEFT,padx=(0,10));C.progress_var=A.StringVar(value=A3);C.progress_label=B.Label(I,textvariable=C.progress_var,font=(Q,10,H),foreground='#555');C.progress_label.pack(side=A.LEFT,expand=D);L=B.Frame(I);L.pack(side=A.RIGHT);C.copy_all_cookies_btn=B.Button(L,text=AQ,command=C.copy_all_cookies,width=15);C.copy_all_cookies_btn.pack(side=A.RIGHT,padx=(5,0));C.copy_all_with_accounts_btn=B.Button(L,text='👤 Copy with IDs',command=C.copy_all_with_accounts_and_password,width=15);C.copy_all_with_accounts_btn.pack(side=A.RIGHT);M=B.LabelFrame(C.main_tab,text='Results',padding=j);M.pack(fill=A.BOTH,expand=D,padx=5,pady=(0,5));E=A.Canvas(M);P=B.Scrollbar(M,orient='vertical',command=E.yview);C.results_frame=B.Frame(E);C.results_frame.bind('<Configure>',lambda e:E.configure(scrollregion=E.bbox('all')));E.create_window((0,0),window=C.results_frame,anchor='nw',width=740);E.configure(yscrollcommand=P.set);P.pack(side=A.RIGHT,fill=A.Y);E.pack(side=A.LEFT,fill=A.BOTH,expand=D)
	def setup_settings_tab(C):N='write';F=B.LabelFrame(C.settings_tab,text='Browser Configuration',padding='10');F.pack(fill=A.X,padx=10,pady=10);G=B.Frame(F);G.pack(fill=A.X,pady=5);C.use_default_var=A.BooleanVar(value=not C.settings.get(a,K));C.default_radio=B.Radiobutton(G,text='Use System Chrome (Recommended)',variable=C.use_default_var,value=D,command=C.on_path_option_changed);C.default_radio.pack(anchor=A.W);H=B.Frame(G);H.pack(fill=A.X,padx=20,pady=2);C.browser_type_var=A.StringVar(value=C.settings.get(b,c));C.chrome_radio=B.Radiobutton(H,text='Google Chrome',variable=C.browser_type_var,value=c,command=C.auto_save_settings);C.chrome_radio.pack(side=A.LEFT,padx=(0,20));C.edge_radio=B.Radiobutton(H,text='Microsoft Edge',variable=C.browser_type_var,value='msedge',command=C.auto_save_settings);C.edge_radio.pack(side=A.LEFT);I=B.Frame(F);I.pack(fill=A.X,pady=5);C.custom_radio=B.Radiobutton(I,text='Use Custom Browser Path',variable=C.use_default_var,value=K,command=C.on_path_option_changed);C.custom_radio.pack(anchor=A.W);J=B.Frame(I);J.pack(fill=A.X,padx=20,pady=5);C.custom_path_var=A.StringVar(value=C.settings[Y]);C.custom_path_entry=B.Entry(J,textvariable=C.custom_path_var,width=50);C.custom_path_entry.pack(side=A.LEFT,fill=A.X,expand=D);C.custom_path_var.trace_add(N,C.auto_save_settings);C.browse_button=B.Button(J,text='Browse...',command=C.browse_for_browser);C.browse_button.pack(side=A.RIGHT,padx=(5,0));L=B.LabelFrame(C.settings_tab,text='Performance Settings',padding='10');L.pack(fill=A.X,padx=10,pady=10);E=B.Frame(L);E.pack(fill=A.X,pady=5);B.Label(E,text='Concurrent Browser Threads:',style=d).pack(side=A.LEFT);C.threads_var=A.StringVar(value=T(C.settings.get(Z,5)));C.threads_entry=B.Entry(E,textvariable=C.threads_var,width=10);C.threads_entry.pack(side=A.LEFT,padx=(10,0));C.threads_var.trace_add(N,C.auto_save_settings);B.Label(E,text='(Default: 5, Range: 1-10)',foreground=l).pack(side=A.LEFT,padx=(10,0));M=B.Frame(C.settings_tab);M.pack(fill=A.X,padx=10,pady=10);C.save_button=B.Button(M,text='Save Settings',command=C.save_settings);C.save_button.pack(side=A.RIGHT);C.on_path_option_changed();C.update_browser_radio_state()
	def setup_about_tab(K):B=A.Frame(K.about_tab);B.pack(fill=A.BOTH,expand=D,padx=20,pady=20);F=A.Frame(B);F.pack(fill=A.X,pady=(0,20));Q=A.Label(F,text=AH,font=(J,24,H),fg='#2c3e50');Q.pack();R=A.Label(F,text='Version 1.0',font=(J,12),fg='#7f8c8d');R.pack(pady=(5,0));L=A.LabelFrame(B,text='About',font=(J,12,H));L.pack(fill=A.X,pady=(0,20));S='Facebook Cookie Manager is a powerful tool designed to help you manage Facebook cookies \nacross multiple accounts efficiently. This application uses mobile browser simulation to \nextract cookies while maintaining security and privacy.\n\nKey Features:\n• Multi-account cookie extraction\n• Mobile browser simulation\n• Secure password handling\n• Batch processing capabilities\n• Custom browser path configuration\n• Thread-based concurrent processing';T=A.Label(L,text=S,font=(J,10),justify=A.LEFT,wraplength=600);T.pack(padx=10,pady=10);M=A.LabelFrame(B,text='Developer',font=(J,12,H));M.pack(fill=A.X,pady=(0,20));C=A.Frame(M);C.pack(fill=A.X,padx=10,pady=10);U=A.Label(C,text=AK,font=(J,14,H),fg='#e74c3c');U.pack();V=A.Label(C,text='Founder of AK Universe',font=(J,12,A1),fg='#8e44ad');V.pack(pady=(5,0));G=A.Frame(C);G.pack(pady=(10,0));W=A.Label(G,text='Developed by: ',font=(J,11,H));W.pack(side=A.LEFT);X=A.Label(G,text='AK Universe',font=(J,11,H),fg='#27ae60');X.pack(side=A.LEFT);I=A.Frame(C);I.pack(pady=(10,0));Y=A.Label(I,text='Visit: ',font=(J,10));Y.pack(side=A.LEFT);E=A.Label(I,text=AN,font=(J,10,'underline'),fg=k,cursor='hand2');E.pack(side=A.LEFT);E.bind(A2,K.open_akuniverse);E.bind(AL,lambda e:E.configure(fg='darkblue'));E.bind(AM,lambda e:E.configure(fg=k));N=A.Frame(C);N.pack(pady=(10,0));Z=A.Label(N,text='This software is completely FREE!',font=(J,12,H),fg='#f39c12');Z.pack();O=A.LabelFrame(B,text='Disclaimer',font=(J,12,H));O.pack(fill=A.X,pady=(0,20));a="This software is provided for educational and legitimate business purposes only. \nUsers are responsible for complying with Facebook's Terms of Service and applicable laws. \nThe developer assumes no responsibility for misuse of this application.";b=A.Label(O,text=a,font=(J,9),justify=A.LEFT,wraplength=600,fg=AJ);b.pack(padx=10,pady=10);P=A.Frame(B);P.pack(fill=A.X,pady=(20,0));c=A.Label(P,text='© 2025 Ameer Khan. All rights reserved.',font=(J,9),fg='#95a5a6');c.pack()
	def on_path_option_changed(A):B=not A.use_default_var.get();A.custom_path_entry.configure(state=P if B else F);A.browse_button.configure(state=P if B else F);A.update_browser_radio_state();A.auto_save_settings()
	def update_browser_radio_state(A):
		D=A.use_default_var.get();B=P if D else F
		if C(A,'chrome_radio'):A.chrome_radio.configure(state=B)
		if C(A,'edge_radio'):A.edge_radio.configure(state=B)
	def auto_save_settings(A,*B):
		if C(A,'_updating_ui')and A._updating_ui:return
		if C(A,'_auto_save_job'):A.root.after_cancel(A._auto_save_job)
		A._auto_save_job=A.root.after(1000,A._perform_auto_save)
	def _perform_auto_save(A):
		try:A.save_settings(show_message=K)
		except E as B:G.warning(f"Auto-save failed: {B}")
	def browse_for_browser(B):
		A=AY.askopenfilename(title='Select Browser Executable',filetypes=[('Executable files','*.exe'),('All files','*.*')])
		if A:B.custom_path_var.set(A)
	async def launch_browser(A,playwright):
		C=playwright
		try:
			if A.settings.get(a)and A.settings.get(Y):
				B=A.settings[Y]
				if L.path.exists(B):return await C.chromium.launch(headless=K,executable_path=B)
				else:G.warning(f"Custom browser path does not exist: {B}")
			D=A.settings.get(b,c);return await C.chromium.launch(headless=K,channel=D)
		except E as F:raise E(f"Could not launch browser: {T(F)}")
	def copy_to_clipboard(A,cookies,button):
		B=button
		for C in A.copy_buttons.values():
			if C!=B:C.configure(text=AR,style=w)
		A.reset_all_cookie_boxes();A.root.clipboard_clear();A.root.clipboard_append(cookies);B.configure(text='Copied!',style=e);A.highlight_cookie_box(B)
	def reset_all_cookie_boxes(A):
		try:
			if C(A,m):
				for B in A.cookie_boxes.values():B.configure(bg=S);B.configure(selectbackground=S)
		except E:pass
	def highlight_cookie_box(A,button):
		try:
			B=M
			for(F,G)in A.copy_buttons.items():
				if G==button:B=F;break
			if B and C(A,m)and B in A.cookie_boxes:D=A.cookie_boxes[B];D.configure(bg=f);D.configure(selectbackground='#ffaaaa')
		except E:pass
	def copy_all_cookies(A):
		G='Copy All'
		try:
			D=[]
			if C(A,i):
				for F in A.results_frame.winfo_children():
					if N(F,B.Frame):A._find_cookies_in_widget(F,D)
			if D:H='\n\n'.join(D);A.root.clipboard_clear();A.root.clipboard_append(H);I.showinfo(G,f"Copied {X(D)} sets of cookies to clipboard!")
			else:I.showinfo(G,'No cookies found to copy.')
		except E as J:I.showerror(U,f"Failed to copy cookies: {T(J)}")
	def _find_cookies_in_widget(F,widget,all_cookies):
		D=all_cookies;B=widget
		try:
			if N(B,V.ScrolledText):
				C=B.get(O,A.END).strip()
				if C and X(C)>10:D.append(C)
			else:
				for G in B.winfo_children():F._find_cookies_in_widget(G,D)
		except E:pass
	def copy_all_with_accounts_and_password(A):
		K='Copy All with Account & Password'
		try:
			F=A.password_input.get().strip()
			if not F:I.showwarning(AS,'Please enter a password first!');return
			D=[]
			if C(A,i):
				for G in A.results_frame.winfo_children():
					if N(G,B.Frame):
						H,J=A._extract_account_data(G)
						if H and J:D.append(f"Account: {H}\nPassword: {F}\nCookies: {J}\n")
			if D:L='\n'+'='*50+'\n'.join(D);A.root.clipboard_clear();A.root.clipboard_append(L);I.showinfo(K,f"Copied {X(D)} accounts with cookies and password to clipboard!")
			else:I.showinfo(K,'No data found to copy.')
		except E as M:I.showerror(U,f"Failed to copy data: {T(M)}")
	def _extract_account_data(A,widget):
		A._temp_username=M;A._temp_cookies=M
		try:A._search_for_account_info(widget)
		except E:pass
		return A._temp_username,A._temp_cookies
	def _search_for_account_info(D,widget):
		C=widget
		try:
			if N(C,B.Label):
				G=C.cget(u)
				if G.startswith('✓'):D._temp_username=G[2:].strip()
			elif N(C,V.ScrolledText):
				F=C.get(O,A.END).strip()
				if F and X(F)>10:D._temp_cookies=F
			for H in C.winfo_children():D._search_for_account_info(H)
		except E:pass
	def update_output_with_copy(D,username,cookies):
		J=cookies;I=username;E=B.Frame(D.results_frame);E.pack(fill=A.X,padx=5,pady=2);K=B.Frame(E);K.pack(fill=A.X,pady=(2,0));B.Label(K,text=f"✓ {I}",style=d).pack(side=A.LEFT);G=B.Button(K,text=AR,style=w,command=lambda b=M:D.copy_to_clipboard(J,b));G.configure(command=lambda:D.copy_to_clipboard(J,G));G.pack(side=A.RIGHT);D.copy_buttons[I]=G;L=B.Frame(E);L.pack(fill=A.X,pady=2);H=V.ScrolledText(L,height=2,width=60,bg=S);H.pack(fill=A.X);H.insert(A.END,J);H.configure(state=F)
		if not C(D,m):D.cookie_boxes={}
		D.cookie_boxes[I]=H;B.Separator(E,orient=AT).pack(fill=A.X,pady=3)
	async def process_accounts_async(A,accounts):
		B=accounts;F=[]
		for C in range(0,X(B),A.MAX_CONCURRENT_TASKS):D=B[C:C+A.MAX_CONCURRENT_TASKS];E=[A.process_single_account(B,C)for(B,C)in D];await W.gather(*E)
	async def process_single_account(A,username,password):
		B=username
		try:
			C=await A.login_and_get_cookies_async(B,password)
			if C:
				H=D
				if A.filter_login_var.get():
					if'c_user='not in C:H=K;G.info(f"Skipping {B}: No c_user found in cookies (login failed)")
				if H:A.root.after(0,lambda:A.update_output_with_copy(B,C));G.info(f"Successfully retrieved cookies for {B}")
				else:A.root.after(0,lambda:A.show_error(B,'Login failed (c_user missing)'))
		except E as F:I=f"Failed - {B}: {T(F)}\n";G.error(f"Error processing {B}: {T(F)}");A.root.after(0,lambda:A.show_error(B,T(F)))
	def show_error(D,username,error):C=B.Frame(D.results_frame);C.pack(fill=A.X,padx=5,pady=2);B.Label(C,text=f"❌ {username} - Failed",foreground='red').pack(anchor=A.W);B.Label(C,text=error,foreground=l).pack(anchor=A.W,padx=(20,0));B.Separator(C,orient=AT).pack(fill=A.X,pady=3)
	async def login_and_get_cookies_async(C,username,password):
		async with A7()as J:
			B=M
			try:
				F=C.get_random_device_config();B=await C.launch_browser(J);G=await B.new_context(user_agent=F[A4],viewport=F[A5],device_scale_factor=F[A6],is_mobile=D);A=await G.new_page();await A.goto(AU,wait_until=n);K=A.url;await A.fill('input[name="email"]',username.strip());await A.fill('input[name="pass"]',password);L=['button[name="login"]','input[type="submit"][value="Log In"]','div[role="button"][aria-label="Log in"]']
				for N in L:
					try:
						H=await A.wait_for_selector(N,timeout=2000)
						if H:
							async with A.expect_navigation(wait_until=n,timeout=30000)as O:await H.click()
							await O.value;await A.wait_for_function(f'window.location.href !== "{K}"',timeout=30000);await A.wait_for_load_state(n,timeout=30000);await A.wait_for_timeout(200);P=await G.cookies();I=C.format_cookies(P)
							if I:return I
							break
					except E:continue
				raise E('Failed to get cookies after login')
			finally:
				if B:await B.close()
	def get_random_device_config(A):B=q.choice(A.MOBILE_DEVICES);C=q.choice(A.MOBILE_USER_AGENTS);return{'device':B,A4:C,A5:{'width':375,'height':667},A6:q.choice([1,2,3])}
	def format_cookies(D,cookies):
		C=['dpr','datr','sb',AV,'xs','fr','ps_l','ps_n','wd','presence'];B=[]
		for A in cookies:
			if A[o]in C:B.append(f"{A[o]}={A["value"]}")
		return';'.join(B)
	def start_processing(B):
		C=B.username_input.get('1.0',A.END);E=B.password_input.get()
		if not B.validate_inputs(C,E):return
		B.clear_results();B.start_button.configure(text='⏳ Processing...',style=A0,state=F);B.progress_var.set('Processing...');G=[(A.strip(),E)for A in C.splitlines()if A.strip()]
		def H():W.run(B.process_accounts_async(G));B.root.after(0,B.processing_complete)
		A8(target=H,daemon=D).start()
	def clear_results(A):
		for B in A.results_frame.winfo_children():B.destroy()
		A.copy_buttons.clear()
		if C(A,m):A.cookie_boxes.clear()
	def validate_inputs(A,usernames,password):
		if not usernames.strip():I.showerror(U,'Please enter Facebook ID(s)');return K
		if not password:I.showerror(U,'Please enter password');return K
		return D
	def format_cookies(D,cookies):
		C=[AV,'xs','fr','datr','sb'];B=[]
		for A in cookies:
			if A[o]in C:B.append(f"{A[o]}={A["value"]}")
		return';'.join(B)
	def processing_complete(A):A.start_button.configure(text=AP,style=e,state=P);A.progress_var.set('Processing complete')
	def clear_all(B):B.username_input.delete(O,A.END);B.password_input.delete(0,A.END);B.clear_results();B.progress_var.set(A3)
	def setup_manual_tab(C):
		G=B.Frame(C.manual_tab,padding='15');G.pack(fill=A.BOTH,expand=D);L=B.Frame(G);L.pack(fill=A.X,pady=(0,10));B.Label(L,text='Multi-Session Manual Extraction',font=(Q,14,H)).pack(side=A.LEFT);C.manual_status_var=A.StringVar(value=A3);B.Label(L,textvariable=C.manual_status_var,font=(Q,10,A1)).pack(side=A.RIGHT);B.Label(G,text="Open browsers, login, and extract. Use 'Reset' if a button gets stuck.",foreground=l).pack(fill=A.X,pady=(0,10));I=B.Frame(G);I.pack(fill=A.BOTH,expand=D);C.manual_controls={}
		for E in range(1,5):N=(E-1)//2;P=(E-1)%2;J=B.LabelFrame(I,text=f"Browser Session {E}",padding='10');J.grid(row=N,column=P,padx=5,pady=5,sticky='nsew');I.grid_columnconfigure(P,weight=1);I.grid_rowconfigure(N,weight=1);K=B.Frame(J);K.pack(fill=A.X,pady=(0,5));R=B.Button(K,text=f"🌐 Open {E}",style=x,command=lambda idx=E:C.open_manual_browser(idx));R.pack(side=A.LEFT,padx=2);T=B.Button(K,text=f"📥 Extract {E}",state=F,style=y,command=lambda idx=E:C.extract_manual_cookies(idx));T.pack(side=A.LEFT,padx=2);U=B.Button(K,text=f"🔄 Reset",style=z,command=lambda idx=E:C.reset_manual_controls(idx));U.pack(side=A.LEFT,padx=2);M=V.ScrolledText(J,height=4,bg=S,font=(AO,9));M.pack(fill=A.BOTH,expand=D,pady=5);B.Button(J,text=AQ,command=lambda t=M:C.copy_to_clipboard_manual(t.get(O,A.END).strip())).pack(anchor=A.E);C.manual_controls[E]={h:R,p:T,AW:M}
	def reset_manual_controls(A,index):
		B=index
		if B in A.manual_controls:C=A.manual_controls[B];C[h].configure(state=P);C[p].configure(state=F);A.manual_status_var.set(f"Session {B} reset")
	def open_manual_browser(A,index):
		B=index
		if B in A.manual_controls:A.manual_controls[B][h].configure(state=F)
		A.manual_status_var.set(f"Opening browser {B}...")
		async def E():await A._launch_manual_browser_async(B)
		def G():
			D=W.new_event_loop();W.set_event_loop(D)
			if not C(A,'manual_loops'):A.manual_loops={}
			A.manual_loops[B]=D;D.run_until_complete(E())
		A8(target=G,daemon=D).start()
	async def _launch_manual_browser_async(A,index):
		B=index
		try:
			H=await A7().start();C=await A.launch_browser(H);F=A.get_random_device_config();J=await C.new_context(user_agent=F[A4],viewport=F[A5],device_scale_factor=F[A6],is_mobile=D);A.manual_sessions[B]={'pw':H,'browser':C,AX:J};L=await J.new_page();await L.goto(AU,wait_until=n);A.root.after(0,lambda:A.manual_controls[B][p].configure(state=P));A.root.after(0,lambda:A.manual_status_var.set(f"Browser {B} open. Please log in."));C.on('disconnected',lambda b,idx=B:A._on_browser_disconnected(idx))
			while C.is_connected():await W.sleep(1)
		except E as K:G.error(f"Error in manual browser {B}: {K}");A.root.after(0,lambda:I.showerror(U,f"Could not launch browser {B}: {K}"));A.root.after(0,lambda:A.manual_controls[B][h].configure(state=P));A.root.after(0,lambda:A.manual_status_var.set(f"Error opening browser {B}"))
	def _on_browser_disconnected(A,index):
		B=index
		if B in A.manual_controls:A.root.after(0,lambda:A.manual_controls[B][p].configure(state=F));A.root.after(0,lambda:A.manual_controls[B][h].configure(state=P))
		A.root.after(0,lambda:A.manual_status_var.set(f"Browser {B} closed"))
	def extract_manual_cookies(B,index):
		A=index
		if A not in B.manual_sessions or A not in B.manual_loops:I.showwarning(AS,f"Session {A} not found.");return
		B.manual_status_var.set(f"Extracting cookies from {A}...");W.run_coroutine_threadsafe(B._extract_cookies_async(A),B.manual_loops[A])
	async def _extract_cookies_async(B,index):
		C=index
		try:
			J=B.manual_sessions[C];K=await J[AX].cookies();D=B.format_cookies(K);F=B.manual_controls[C][AW]
			if D:B.root.after(0,lambda:F.delete(O,A.END));B.root.after(0,lambda:F.insert(A.END,D));B.root.after(0,lambda:B.manual_status_var.set(f"Cookies from {C} extracted!"))
			else:B.root.after(0,lambda:I.showwarning('Extraction',f"No cookies found in session {C}."));B.root.after(0,lambda:B.manual_status_var.set(f"Extraction {C} failed"))
		except E as H:G.error(f"Error extracting cookies from {C}: {H}");B.root.after(0,lambda:I.showerror(U,f"Extraction {C} failed: {H}"));B.root.after(0,lambda:B.manual_status_var.set(f"Error in extraction {C}"))
	def copy_to_clipboard_manual(A,text):
		if not text:return
		A.root.clipboard_clear();A.root.clipboard_append(text);I.showinfo('Copied','Cookies copied to clipboard!')
	def run(A):A.root.mainloop()
if __name__=='__main__':Ac=Ab();Ac.run()
