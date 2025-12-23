export default defineEventHandler(() => {
  return {
    hw1: [
      {
        id: 'task01',
        name: 'Базовый декодер видеокадров',
        description: 'Реализация функции чтения кадров из видео с помощью PyAV',
        outputs: ['task01_frames.png'],
        hasReport: false
      },
      {
        id: 'task02',
        name: 'Dataset для видеоклипов',
        description: 'Создание класса VideoDataset для PyTorch',
        outputs: [],
        hasReport: false
      },
      {
        id: 'task03',
        name: 'Параллельная загрузка данных',
        description: 'Измерение throughput при разных num_workers',
        outputs: ['task03_throughput.png'],
        hasReport: false
      },
      {
        id: 'task04',
        name: 'Профилирование пайплайна',
        description: 'Измерение времени выполнения этапов пайплайна',
        outputs: ['task04_profiling.png'],
        hasReport: false
      },
      {
        id: 'task05',
        name: 'Prefetch и pinned memory',
        description: 'Сравнение FPS и jitter с/без prefetch',
        outputs: ['task05_prefetch.png'],
        hasReport: false
      },
      {
        id: 'task06',
        name: 'Pipeline overlap',
        description: 'Перекрытие декодирования и инференса',
        outputs: [],
        hasReport: false
      },
      {
        id: 'task07',
        name: 'Аппаратное декодирование',
        description: 'Сравнение CPU и GPU декодирования',
        outputs: [],
        hasReport: false
      },
      {
        id: 'task08',
        name: 'GPU препроцессинг',
        description: 'Сравнение CPU vs GPU препроцессинга',
        outputs: ['task08_gpu_preprocess.png'],
        hasReport: false
      },
      {
        id: 'task09',
        name: 'Стабильность FPS',
        description: 'Измерение стабильности FPS и коэффициента вариации',
        outputs: ['task09_fps_stability.png'],
        hasReport: false
      },
      {
        id: 'task10',
        name: 'Real-time пайплайн',
        description: 'Метрики real-time пайплайна',
        outputs: [],
        hasReport: true,
        reportFile: 'task10_report.txt'
      }
    ],
    hw2: {
      variant_a: {
        name: 'Система временной стабилизации масок',
        description: 'Сглаживание масок во времени для уменьшения мерцания',
        methods: ['window', 'motion', 'median'],
        outputs: ['iou_comparison.png', 'masks_comparison.png', 'stability_maps.png']
      },
      variant_b: {
        name: 'VOS с переносом маски',
        description: 'Video Object Segmentation с переносом маски через оптический поток',
        outputs: [
          'initial_mask.png',
          'comparison_all_methods.png',
          'error_analysis_Forward.png',
          'error_analysis_Bidirectional.png',
          'error_analysis_Full_Pipeline.png'
        ]
      }
    }
  }
})

