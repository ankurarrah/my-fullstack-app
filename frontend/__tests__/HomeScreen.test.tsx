import React from 'react';
import { render } from '@testing-library/react-native';
import HomeScreen from '../src/screens/HomeScreen';

describe('HomeScreen', () => {
  it('renders correctly', () => {
    const { getByText } = render(<HomeScreen />);
    expect(getByText('Welcome to the Home Screen')).toBeTruthy();
  });

  it('displays the correct content', () => {
    const { getByText } = render(<HomeScreen />);
    expect(getByText('Some important content')).toBeTruthy();
  });
});