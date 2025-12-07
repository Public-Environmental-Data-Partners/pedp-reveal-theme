/**
 * PEDP Visualization Library
 *
 * A standalone library providing PEDP-branded defaults for data visualizations.
 * Designed to work with Observable Plot, Chart.js, and vanilla D3.
 *
 * Usage:
 *   import { pedpColors, pedpTheme, createBarChart, createLineChart } from './pedp-viz.js';
 *
 * Or in browser:
 *   <script src="pedp-viz.js"></script>
 *   const chart = PEDP.createBarChart(container, data, options);
 */

(function(global) {
  'use strict';

  // =============================================================================
  // PEDP Brand Colors
  // =============================================================================

  const pedpColors = {
    // Primary palette
    offblack: '#42413D',
    mutedBrown: '#6D6659',
    darkGreen: '#324A3D',
    lightGreen: '#C4EDAC',
    mediumGreen: '#7AC473',
    beige: '#EBE4DB',
    offwhite: '#FFFCF8',
    warmBeige: '#DFD7CB',

    // Extended accent colors
    accentBlue: '#7CA9D8',
    accentPurple: '#9B7FB8',
    warning: '#E8B563',
    danger: '#D88888',

    // Semantic aliases
    text: '#42413D',
    textSecondary: '#6D6659',
    background: '#FFFCF8',
    primary: '#7AC473',
    secondary: '#6D6659',
    accent: '#7AC473',

    // Categorical color scales (for charts with multiple series)
    categorical: [
      '#7AC473',  // medium-green
      '#7CA9D8',  // accent-blue
      '#9B7FB8',  // accent-purple
      '#E8B563',  // warning/amber
      '#324A3D',  // dark-green
      '#6D6659',  // muted-brown
      '#C4EDAC',  // light-green
      '#D88888'   // danger/red
    ],

    // Sequential color scales (for continuous data)
    sequentialGreen: [
      '#FFFCF8',  // offwhite
      '#C4EDAC',  // light-green
      '#7AC473',  // medium-green
      '#324A3D'   // dark-green
    ],

    sequentialBrown: [
      '#FFFCF8',  // offwhite
      '#EBE4DB',  // beige
      '#DFD7CB',  // warm-beige
      '#6D6659',  // muted-brown
      '#42413D'   // offblack
    ],

    // Diverging scale (for data with positive/negative)
    diverging: [
      '#D88888',  // danger (negative)
      '#EBE4DB',  // beige (neutral)
      '#7AC473'   // medium-green (positive)
    ]
  };

  // =============================================================================
  // PEDP Typography
  // =============================================================================

  const pedpTypography = {
    fontFamily: "'Figtree', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif",
    fontFamilySerif: "'Source Serif 4', Georgia, serif",

    // Font weights
    weightLight: 300,
    weightRegular: 400,
    weightMedium: 500,
    weightSemiBold: 600,
    weightBold: 700,

    // Recommended sizes for charts
    sizes: {
      title: 24,
      subtitle: 16,
      axisLabel: 14,
      axisTick: 12,
      legend: 12,
      annotation: 11,
      tooltip: 13
    }
  };

  // =============================================================================
  // PEDP Theme Configuration
  // =============================================================================

  const pedpTheme = {
    colors: pedpColors,
    typography: pedpTypography,

    // Chart dimensions
    defaultWidth: 800,
    defaultHeight: 400,

    // Spacing
    margin: { top: 40, right: 30, bottom: 50, left: 60 },

    // Grid lines
    gridColor: '#DFD7CB',
    gridOpacity: 0.5,
    gridStrokeWidth: 1,

    // Axis styling
    axisColor: '#6D6659',
    axisStrokeWidth: 1,

    // Animation
    transitionDuration: 300,

    // Legend
    legendPosition: 'top',
    legendSpacing: 20
  };

  // =============================================================================
  // Chart.js Theme Configuration
  // =============================================================================

  const chartJsDefaults = {
    // Global defaults for Chart.js
    responsive: true,
    maintainAspectRatio: true,

    plugins: {
      legend: {
        position: 'top',
        labels: {
          font: {
            family: pedpTypography.fontFamily,
            size: pedpTypography.sizes.legend,
            weight: pedpTypography.weightMedium
          },
          color: pedpColors.text,
          padding: 16,
          usePointStyle: true
        }
      },
      title: {
        display: false,
        font: {
          family: pedpTypography.fontFamily,
          size: pedpTypography.sizes.title,
          weight: pedpTypography.weightSemiBold
        },
        color: pedpColors.text,
        padding: { bottom: 16 }
      },
      tooltip: {
        backgroundColor: pedpColors.offblack,
        titleFont: {
          family: pedpTypography.fontFamily,
          size: pedpTypography.sizes.tooltip,
          weight: pedpTypography.weightSemiBold
        },
        bodyFont: {
          family: pedpTypography.fontFamily,
          size: pedpTypography.sizes.tooltip
        },
        padding: 12,
        cornerRadius: 4,
        displayColors: true
      }
    },

    scales: {
      x: {
        grid: {
          color: pedpColors.warmBeige,
          lineWidth: 1
        },
        ticks: {
          font: {
            family: pedpTypography.fontFamily,
            size: pedpTypography.sizes.axisTick
          },
          color: pedpColors.textSecondary
        },
        title: {
          font: {
            family: pedpTypography.fontFamily,
            size: pedpTypography.sizes.axisLabel,
            weight: pedpTypography.weightMedium
          },
          color: pedpColors.text
        }
      },
      y: {
        grid: {
          color: pedpColors.warmBeige,
          lineWidth: 1
        },
        ticks: {
          font: {
            family: pedpTypography.fontFamily,
            size: pedpTypography.sizes.axisTick
          },
          color: pedpColors.textSecondary
        },
        title: {
          font: {
            family: pedpTypography.fontFamily,
            size: pedpTypography.sizes.axisLabel,
            weight: pedpTypography.weightMedium
          },
          color: pedpColors.text
        }
      }
    },

    elements: {
      bar: {
        borderRadius: 4,
        borderSkipped: false
      },
      line: {
        tension: 0.3,
        borderWidth: 2
      },
      point: {
        radius: 4,
        hoverRadius: 6
      }
    }
  };

  // =============================================================================
  // Helper Functions
  // =============================================================================

  /**
   * Get a color from the categorical palette by index
   * @param {number} index - Color index
   * @returns {string} Hex color
   */
  function getCategoricalColor(index) {
    return pedpColors.categorical[index % pedpColors.categorical.length];
  }

  /**
   * Interpolate between colors in a sequential scale
   * @param {number} value - Value between 0 and 1
   * @param {string[]} scale - Array of hex colors
   * @returns {string} Interpolated hex color
   */
  function interpolateColor(value, scale = pedpColors.sequentialGreen) {
    const clampedValue = Math.max(0, Math.min(1, value));
    const index = clampedValue * (scale.length - 1);
    const lower = Math.floor(index);
    const upper = Math.ceil(index);

    if (lower === upper) return scale[lower];

    const t = index - lower;
    return lerpColor(scale[lower], scale[upper], t);
  }

  /**
   * Linear interpolation between two hex colors
   */
  function lerpColor(color1, color2, t) {
    const r1 = parseInt(color1.slice(1, 3), 16);
    const g1 = parseInt(color1.slice(3, 5), 16);
    const b1 = parseInt(color1.slice(5, 7), 16);

    const r2 = parseInt(color2.slice(1, 3), 16);
    const g2 = parseInt(color2.slice(3, 5), 16);
    const b2 = parseInt(color2.slice(5, 7), 16);

    const r = Math.round(r1 + (r2 - r1) * t);
    const g = Math.round(g1 + (g2 - g1) * t);
    const b = Math.round(b1 + (b2 - b1) * t);

    return `#${r.toString(16).padStart(2, '0')}${g.toString(16).padStart(2, '0')}${b.toString(16).padStart(2, '0')}`;
  }

  /**
   * Apply PEDP theme to Chart.js globally
   * Call this once before creating any charts
   */
  function applyChartJsTheme() {
    if (typeof Chart !== 'undefined') {
      Chart.defaults.font.family = pedpTypography.fontFamily;
      Chart.defaults.color = pedpColors.text;
      Chart.defaults.backgroundColor = pedpColors.categorical;
      Chart.defaults.borderColor = pedpColors.warmBeige;

      // Apply plugin defaults
      Object.assign(Chart.defaults.plugins.legend, chartJsDefaults.plugins.legend);
      Object.assign(Chart.defaults.plugins.title, chartJsDefaults.plugins.title);
      Object.assign(Chart.defaults.plugins.tooltip, chartJsDefaults.plugins.tooltip);
    }
  }

  // =============================================================================
  // Chart Creation Functions (Chart.js-based)
  // =============================================================================

  /**
   * Create a PEDP-styled bar chart
   * @param {HTMLElement|string} container - Container element or selector
   * @param {Object} data - Chart data { labels: [], datasets: [] }
   * @param {Object} options - Additional options
   * @returns {Chart} Chart.js instance
   */
  function createBarChart(container, data, options = {}) {
    const ctx = getContext(container);

    // Apply PEDP colors to datasets
    const styledData = {
      ...data,
      datasets: data.datasets.map((dataset, i) => ({
        ...dataset,
        backgroundColor: dataset.backgroundColor || getCategoricalColor(i),
        borderColor: dataset.borderColor || getCategoricalColor(i),
        borderWidth: dataset.borderWidth || 0
      }))
    };

    return new Chart(ctx, {
      type: 'bar',
      data: styledData,
      options: mergeOptions(chartJsDefaults, options)
    });
  }

  /**
   * Create a PEDP-styled line chart
   * @param {HTMLElement|string} container - Container element or selector
   * @param {Object} data - Chart data { labels: [], datasets: [] }
   * @param {Object} options - Additional options
   * @returns {Chart} Chart.js instance
   */
  function createLineChart(container, data, options = {}) {
    const ctx = getContext(container);

    const styledData = {
      ...data,
      datasets: data.datasets.map((dataset, i) => ({
        ...dataset,
        borderColor: dataset.borderColor || getCategoricalColor(i),
        backgroundColor: dataset.backgroundColor || getCategoricalColor(i) + '20',
        pointBackgroundColor: dataset.pointBackgroundColor || getCategoricalColor(i),
        pointBorderColor: dataset.pointBorderColor || pedpColors.offwhite,
        pointBorderWidth: 2
      }))
    };

    return new Chart(ctx, {
      type: 'line',
      data: styledData,
      options: mergeOptions(chartJsDefaults, options)
    });
  }

  /**
   * Create a PEDP-styled doughnut/pie chart
   * @param {HTMLElement|string} container - Container element or selector
   * @param {Object} data - Chart data { labels: [], datasets: [] }
   * @param {Object} options - Additional options
   * @returns {Chart} Chart.js instance
   */
  function createDoughnutChart(container, data, options = {}) {
    const ctx = getContext(container);

    const styledData = {
      ...data,
      datasets: data.datasets.map(dataset => ({
        ...dataset,
        backgroundColor: dataset.backgroundColor || pedpColors.categorical,
        borderColor: dataset.borderColor || pedpColors.offwhite,
        borderWidth: dataset.borderWidth || 2
      }))
    };

    const doughnutOptions = {
      ...chartJsDefaults,
      cutout: options.cutout || '60%',
      plugins: {
        ...chartJsDefaults.plugins,
        legend: {
          ...chartJsDefaults.plugins.legend,
          position: 'right'
        }
      }
    };

    return new Chart(ctx, {
      type: 'doughnut',
      data: styledData,
      options: mergeOptions(doughnutOptions, options)
    });
  }

  /**
   * Create a PEDP-styled horizontal bar chart
   * @param {HTMLElement|string} container - Container element or selector
   * @param {Object} data - Chart data { labels: [], datasets: [] }
   * @param {Object} options - Additional options
   * @returns {Chart} Chart.js instance
   */
  function createHorizontalBarChart(container, data, options = {}) {
    const ctx = getContext(container);

    const styledData = {
      ...data,
      datasets: data.datasets.map((dataset, i) => ({
        ...dataset,
        backgroundColor: dataset.backgroundColor || getCategoricalColor(i),
        borderColor: dataset.borderColor || getCategoricalColor(i),
        borderWidth: 0
      }))
    };

    return new Chart(ctx, {
      type: 'bar',
      data: styledData,
      options: mergeOptions(chartJsDefaults, {
        indexAxis: 'y',
        ...options
      })
    });
  }

  /**
   * Create a PEDP-styled area chart
   * @param {HTMLElement|string} container - Container element or selector
   * @param {Object} data - Chart data { labels: [], datasets: [] }
   * @param {Object} options - Additional options
   * @returns {Chart} Chart.js instance
   */
  function createAreaChart(container, data, options = {}) {
    const ctx = getContext(container);

    const styledData = {
      ...data,
      datasets: data.datasets.map((dataset, i) => ({
        ...dataset,
        fill: true,
        borderColor: dataset.borderColor || getCategoricalColor(i),
        backgroundColor: dataset.backgroundColor || getCategoricalColor(i) + '40',
        pointBackgroundColor: dataset.pointBackgroundColor || getCategoricalColor(i)
      }))
    };

    return new Chart(ctx, {
      type: 'line',
      data: styledData,
      options: mergeOptions(chartJsDefaults, options)
    });
  }

  // =============================================================================
  // Utility Functions
  // =============================================================================

  function getContext(container) {
    if (typeof container === 'string') {
      container = document.querySelector(container);
    }

    // If container is a canvas, use it directly
    if (container.tagName === 'CANVAS') {
      return container.getContext('2d');
    }

    // Otherwise, create a canvas inside the container
    let canvas = container.querySelector('canvas');
    if (!canvas) {
      canvas = document.createElement('canvas');
      container.appendChild(canvas);
    }
    return canvas.getContext('2d');
  }

  function mergeOptions(defaults, overrides) {
    const result = { ...defaults };

    for (const key in overrides) {
      if (overrides[key] && typeof overrides[key] === 'object' && !Array.isArray(overrides[key])) {
        result[key] = mergeOptions(defaults[key] || {}, overrides[key]);
      } else {
        result[key] = overrides[key];
      }
    }

    return result;
  }

  // =============================================================================
  // Sample Data Generators (for demos)
  // =============================================================================

  const sampleData = {
    /**
     * Generate sample data for datasets archived over time
     */
    datasetsArchived: function() {
      return {
        labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
        datasets: [{
          label: 'Datasets Archived',
          data: [12, 28, 45, 62, 78, 95, 108, 124, 142, 158, 175, 192]
        }]
      };
    },

    /**
     * Generate sample data for data sources by category
     */
    dataSourcesByCategory: function() {
      return {
        labels: ['EPA', 'NOAA', 'DOE', 'USGS', 'NASA', 'CDC'],
        datasets: [{
          label: 'Datasets by Agency',
          data: [45, 38, 28, 22, 18, 12]
        }]
      };
    },

    /**
     * Generate sample data for preservation status
     */
    preservationStatus: function() {
      return {
        labels: ['Fully Archived', 'In Progress', 'At Risk', 'Needs Review'],
        datasets: [{
          data: [156, 48, 32, 24]
        }]
      };
    },

    /**
     * Generate sample multi-series data for comparison
     */
    archiveComparison: function() {
      return {
        labels: ['Q1', 'Q2', 'Q3', 'Q4'],
        datasets: [
          {
            label: '2024',
            data: [25, 48, 72, 95]
          },
          {
            label: '2025',
            data: [42, 85, 128, 175]
          }
        ]
      };
    },

    /**
     * Generate sample time series data
     */
    monthlyActivity: function() {
      const months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'];
      return {
        labels: months,
        datasets: [
          {
            label: 'Pages Archived',
            data: [1200, 1850, 2400, 3100, 4200, 5800]
          },
          {
            label: 'Tools Restored',
            data: [3, 5, 8, 12, 15, 18]
          }
        ]
      };
    }
  };

  // =============================================================================
  // Export
  // =============================================================================

  const PEDP = {
    // Colors and theme
    colors: pedpColors,
    typography: pedpTypography,
    theme: pedpTheme,
    chartJsDefaults: chartJsDefaults,

    // Helper functions
    getCategoricalColor,
    interpolateColor,
    applyChartJsTheme,

    // Chart creation
    createBarChart,
    createLineChart,
    createDoughnutChart,
    createHorizontalBarChart,
    createAreaChart,

    // Sample data for demos
    sampleData
  };

  // Export for different module systems
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = PEDP;
  } else if (typeof define === 'function' && define.amd) {
    define(function() { return PEDP; });
  } else {
    global.PEDP = PEDP;
  }

})(typeof window !== 'undefined' ? window : this);
