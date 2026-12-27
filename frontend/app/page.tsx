export default function HomePage() {
  return (
    <main className="page">
      <section className="hero">
        <p className="eyebrow">AUTOMOTIVE AI PLATFORM · FOUNDATION</p>
        <h1>Автомобильная платформа нового поколения</h1>
        <p className="intro">
          Каталог автомобилей, прозрачный расчёт импорта и интеллектуальный подбор
          в единой системе.
        </p>
        <div className="status"><span className="dot" />Новый интерфейс разворачивается отдельно от опубликованного каталога.</div>
      </section>
      <section className="grid">
        <article><span>01</span><h2>Каталог</h2><p>Модели и точные модификации с проверяемыми характеристиками.</p></article>
        <article><span>02</span><h2>Расчёт импорта</h2><p>Стоимость автомобиля, логистика, пошлины и оформление.</p></article>
        <article><span>03</span><h2>ИИ-консультант</h2><p>Подбор и сравнение на основе структурированных данных.</p></article>
        <article><span>04</span><h2>CRM</h2><p>Заявки, клиенты и контроль этапов сделки.</p></article>
      </section>
      <footer>Версия платформы 0.1.0 · Начальный каркас</footer>
    </main>
  );
}
