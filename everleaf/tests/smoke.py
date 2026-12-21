import os
from playwright.sync_api import sync_playwright,expect
BASE=os.getenv('EVERLEAF_URL','http://127.0.0.1:5173/').rstrip('/')+'/'
with sync_playwright() as pw:
 b=pw.chromium.launch(headless=True,executable_path=os.getenv('CHROMIUM_PATH') or None,args=['--no-sandbox','--disable-dev-shm-usage'])
 p=b.new_page(viewport={'width':1440,'height':900})
 def audit():
  issues=p.evaluate("""() => {
    const ids=[...document.querySelectorAll('[id]')].map(e=>e.id);
    const issues=ids.filter((id,i)=>ids.indexOf(id)!==i).map(id=>'duplicate id: '+id);
    for(const e of document.querySelectorAll('a[href],button,input,select')){
      if(!e.id)issues.push('missing id: '+e.outerHTML);
      if(e.tagName!=='A'&&!e.name)issues.push('missing name: '+e.outerHTML);
      if(e.tagName==='BUTTON'&&!e.value)issues.push('missing value: '+e.outerHTML);
    }
    const buttons=[...document.querySelectorAll('button')].map(e=>e.name+'|'+e.value);
    if(new Set(buttons).size!==buttons.length)issues.push('duplicate button signatures');
    return issues;
  }""")
  assert not issues, issues
 errors=[]
 p.on('pageerror',lambda e: errors.append(str(e)))
 p.goto(BASE)
 expect(p.get_by_role('heading',name='Новые поступления')).to_be_visible()
 audit()
 html=p.locator('#root').evaluate('(e)=>e.outerHTML')
 p.get_by_role('checkbox',name='Тёмная тема').check(force=True)
 assert p.locator('html').evaluate('(e)=>getComputedStyle(e).backgroundColor')=='rgb(32, 44, 36)'
 assert p.locator('#root').evaluate('(e)=>e.outerHTML')==html, 'theme changed serialized DOM'
 p.get_by_role('checkbox',name='Тёмная тема').uncheck(force=True)
 p.get_by_role('button',name='Подписаться').click()
 expect(p.get_by_role('alert')).to_contain_text('корректный email')
 audit()
 p.locator('#newsletter-email').fill('reader@example.test')
 p.get_by_role('button',name='Подписаться').click()
 expect(p.get_by_role('status')).to_contain_text('подписались')
 audit()
 p.get_by_role('button',name='Войти в аккаунт').click()
 p.get_by_role('button',name='Войти',exact=True).click()
 expect(p.get_by_role('alert')).to_contain_text('Неверная')
 audit()
 p.get_by_role('button',name='Заполнить тестовые данные').click()
 p.get_by_role('button',name='Войти',exact=True).click()
 expect(p.get_by_role('dialog')).to_contain_text('reader@example.test')
 audit()
 p.keyboard.press('Escape')
 expect(p.get_by_role('dialog')).to_have_count(0)
 audit()
 p.get_by_role('link',name='Грозовой перевал',exact=True).first.click()
 expect(p.get_by_role('heading',name='Грозовой перевал')).to_be_visible()
 audit()
 p.get_by_role('button',name='Следующий вид').click()
 expect(p.get_by_text('Деталь обложки · 2/2')).to_be_visible()
 audit()
 p.get_by_role('button',name='Увеличить изображение').click()
 expect(p.get_by_role('dialog')).to_be_visible()
 audit()
 p.keyboard.press('Escape')
 p.get_by_role('button',name='Проверить наличие').click()
 expect(p.get_by_text('Проверяем наличие…')).to_be_visible()
 audit()
 expect(p.get_by_text('В наличии — 4 экземпляра.')).to_be_visible(timeout=5000)
 audit()
 p.get_by_label('Магазин',exact=True).select_option('remote')
 p.get_by_role('button',name='Проверить наличие').click()
 expect(p.get_by_text('Не удалось получить данные склада.')).to_be_visible(timeout=5000)
 audit()
 p.get_by_role('button',name='Доставка и возврат').click()
 expect(p.get_by_text('Самовывоз из магазина или курьерская доставка.',exact=False)).to_be_visible()
 audit()
 p.get_by_role('button',name='Добавить в корзину').click()
 p.get_by_role('dialog').get_by_role('link',name='Перейти в корзину').click()
 p.get_by_role('link',name='Оформить заказ').click()
 p.get_by_role('button',name='Продолжить',exact=True).click()
 expect(p.get_by_role('alert')).to_contain_text('Укажите имя')
 audit()
 p.get_by_role('button',name='Заполнить тестовые данные').click()
 p.get_by_role('button',name='Продолжить',exact=True).click()
 p.get_by_role('radio',name='Курьерская доставка').check()
 expect(p.get_by_label('Адрес доставки')).to_be_visible()
 audit()
 p.get_by_role('button',name='Продолжить',exact=True).click()
 p.get_by_role('radio',name='Онлайн (имитация)').check()
 p.get_by_role('button',name='Оформить заказ').click()
 expect(p.get_by_role('heading',name='Заказ оформлен')).to_be_visible()
 audit()
 p.get_by_role('link',name='Продолжить покупки').click()
 p.get_by_role('button',name='Список',exact=True).click()
 expect(p.locator('.book-list')).to_be_visible()
 audit()
 p.get_by_role('button',name='Сетка',exact=True).click()
 if p.get_by_role('button',name='Показать ещё книги').count():
  p.evaluate('window.scrollTo(0, document.body.scrollHeight)')
  if p.locator('.book-card').count()<8 and p.get_by_role('button',name='Показать ещё книги').count():
   p.get_by_role('button',name='Показать ещё книги').evaluate('(e)=>e.click()')
 expect(p.locator('.book-card')).to_have_count(8)
 audit()
 p.goto(BASE+'?fault=color,spacing#/catalog')
 expect(p.locator('html')).to_have_class('fault-color fault-spacing')
 audit()
 assert p.locator('.book-grid').evaluate('(e)=>getComputedStyle(e).gap')=='5px'
 for w,h in [(375,812),(768,1024),(1440,900)]:
  p.set_viewport_size({'width':w,'height':h})
  p.goto(BASE)
  expect(p.get_by_role('heading',name='Новые поступления')).to_be_visible()
  audit()
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth'), f'overflow {w}'
  p.goto(BASE+'#/catalog')
  expect(p.get_by_role('heading',name='Каталог',exact=True)).to_be_visible()
  audit()
  assert p.evaluate('document.documentElement.scrollWidth <= innerWidth'),f'catalog overflow {w}'
 assert not errors,errors
 print('PASS: theme, subscription, login, gallery, async stock, accordion, checkout, catalog view and loading, CSS faults, responsive widths, no JS errors.')
 b.close()
