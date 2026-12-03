
(function () {
  'use strict';
  document.querySelectorAll('.quiz').forEach(function (quiz) {
    var form = quiz.querySelector('form');
    var status = quiz.querySelector('.quiz-status');
    var submit = form.querySelector('[type="submit"]');
    var answer = document.getElementById(submit.getAttribute('aria-controls'));
    var explanation = form.querySelector('textarea');
    function clearFeedback() {
      answer.hidden = true;
      answer.open = false;
      status.textContent = '';
      submit.setAttribute('aria-expanded', 'false');
    }
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      clearFeedback();
      var selected = form.querySelector('input:checked');
      if (explanation ? !explanation.value.trim() : !selected) {
        status.textContent = explanation ? '请先写下你的解释，再查看参考答案。' : '请先选择一个答案。';
        (explanation || form.querySelector('input')).focus();
        return;
      }
      status.textContent = explanation
        ? '参考答案已展开，请对照你的解释；本题不自动评分。'
        : selected.dataset.correct === 'true'
          ? '选择正确。请继续阅读原因。'
          : '这次选择不正确，请对照下面的解释。';
      answer.hidden = false;
      answer.open = true;
      submit.setAttribute('aria-expanded', 'true');
    });
    form.addEventListener('input', clearFeedback);
    form.addEventListener('change', clearFeedback);
    form.addEventListener('reset', function () {
      clearFeedback();
      (explanation || form.querySelector('input')).focus();
    });
    clearFeedback();
    answer.classList.add('quiz-answer');
    form.hidden = false;
  });
}());
